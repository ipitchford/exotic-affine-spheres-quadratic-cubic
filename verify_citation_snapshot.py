#!/usr/bin/env python3
# SPDX-License-Identifier: CC0-1.0
"""Verify the committed WordPress snapshot and optional live citation routes.

The default check is deterministic and offline.  ``--live`` adds a
release-time, multi-route check.  A missing or cache-hidden live route is an
escalation, not automatic evidence that a citation is false; conflicting
content for an existing comment is a hard failure.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parent
SNAPSHOT_PATH = ROOT / "thread_snapshot_2026-07-28.json"
SOURCES_PATH = ROOT / "SOURCES.md"
PAPER_PATH = ROOT / "paper.tex"
POST_URL = (
    "https://sbseminar.wordpress.com/2026/07/20/"
    "the-new-counterexample-to-the-jacobian-conjecture/"
)
REPLIES_API = (
    "https://public-api.wordpress.com/rest/v1.1/sites/1217555/"
    "posts/7032/replies/?number=100"
)
SNAPSHOT_SHA256 = (
    "e2e099869b2bc94e7e17c5691429f97c44f08f52474461cf2cb1729a0d86bf24"
)
USER_AGENT = "candidate-citation-audit/1.0 (+https://github.com/ipitchford)"

REQUIRED_COMMENTS: dict[int, dict[str, Any]] = {
    27960: {
        "author": "Skooi",
        "date": "2026-07-21T05:23:22-08:00",
        "needles": [
            "the answer is no for every d ≥ 4",
            "in any characteristic",
            "giving determinant d−2",
        ],
    },
    27965: {
        "author": "Shubhodip Mondal",
        "date": "2026-07-21T12:05:38-08:00",
        "needles": [
            "I did not check carefully",
            "we must have |a-b|=1",
            "source is not affine for m=2",
        ],
    },
    27968: {
        "author": "David Speyer",
        "date": "2026-07-21T15:10:41-08:00",
        "needles": [
            "Skooi also makes the same observation",
            "fibers are complements of many hyperplanes",
            "point counts gets really complicated",
        ],
    },
}

ECOSYSTEM_SOURCES: list[dict[str, Any]] = [
    {
        "name": "Gallagher Zenodo record",
        "snapshot_comment": 27973,
        "snapshot_url": "https://zenodo.org/records/21479195",
        "live_url": "https://zenodo.org/api/records/21479195",
        "needles": [
            "An infinite family of counterexamples to the Jacobian Conjecture",
            "Alexis, Gallagher",
            "10.5281/zenodo.21479195",
        ],
    },
    {
        "name": "Gallagher explainer",
        "snapshot_comment": 27973,
        "snapshot_url": "https://jacobianfun.org/jacobian-explained",
        "live_url": "https://jacobianfun.org/jacobian-explained",
        "needles": ["The Jacobian counterexample, explained", "Alexis Gallagher"],
    },
    {
        "name": "Speyer tangent-sweep note",
        "snapshot_comment": 27989,
        "snapshot_url": (
            "https://sbseminar.wordpress.com/wp-content/uploads/2026/07/"
            "jacobiantangentsweep.pdf"
        ),
        "live_url": (
            "https://sbseminar.wordpress.com/wp-content/uploads/2026/07/"
            "jacobiantangentsweep.pdf"
        ),
        "sha256": (
            "c0ff747adf69e8c76408764d2edfc6c2c44c99da749305234bb41f878f535e18"
        ),
    },
    {
        "name": "Levinson post",
        "snapshot_comment": 27975,
        "snapshot_url": (
            "https://levjake.wordpress.com/2026/07/22/"
            "the-jacobian-conjecture-counterexample/"
        ),
        "live_url": (
            "https://levjake.wordpress.com/2026/07/22/"
            "the-jacobian-conjecture-counterexample/"
        ),
        "needles": [
            "The Jacobian conjecture counterexample, via classical projective geometry"
        ],
    },
    {
        "name": "van Dobben de Bruyn post",
        "snapshot_comment": 27984,
        "snapshot_url": (
            "https://lovelylittlelemmas.rjprojects.net/"
            "a-nearly-coordinate-free-counterexample-to-the-jacobian-conjecture/"
        ),
        "live_url": (
            "https://lovelylittlelemmas.rjprojects.net/"
            "a-nearly-coordinate-free-counterexample-to-the-jacobian-conjecture/"
        ),
        "needles": [
            "A nearly coordinate-free counterexample to the Jacobian conjecture",
            "23 July 2026",
        ],
    },
    {
        "name": "Litt post",
        "snapshot_comment": 27958,
        "snapshot_url": "https://x.com/littmath/status/2079353531430289734",
        "live_url": (
            "https://publish.twitter.com/oembed?"
            "url=https://twitter.com/littmath/status/2079353531430289734"
        ),
        "needles": ["Daniel Litt", "A^1 bundle over A^2"],
    },
    {
        "name": "Silberman characteristic-p comment",
        "snapshot_comment": 27956,
        "snapshot_url": f"{POST_URL}#comment-27956",
        "live_url": (
            "https://public-api.wordpress.com/rest/v1.1/sites/1217555/"
            "comments/27956"
        ),
        "needles": [
            "Lior Silberman",
            "separable Jacobian Conjecture in characteristic",
        ],
    },
    {
        "name": "Meng-Yang Hessian preprint",
        "snapshot_comment": 27996,
        "snapshot_url": "https://arxiv.org/abs/2607.22198",
        "live_url": "https://export.arxiv.org/api/query?id_list=2607.22198",
        "needles": [
            "A five-variable counterexample to the Hessian conjecture",
            "Guowu Meng",
            "Liang Yang",
        ],
    },
    {
        "name": "Long SU(2) preprint",
        "snapshot_comment": 27981,
        "snapshot_url": "arXiv:2607.19012",
        "live_url": "https://export.arxiv.org/api/query?id_list=2607.19012",
        "needles": [
            "Counterexamples to the xz-Conjecture",
            "Christopher D. Long",
        ],
    },
]


class VerificationError(RuntimeError):
    """A deterministic or live citation verification failure."""


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def normalize_html(value: str) -> str:
    without_tags = re.sub(r"<[^>]+>", " ", value)
    return " ".join(html.unescape(without_tags).split())


def comment_url(comment_id: int) -> str:
    return f"{POST_URL}#comment-{comment_id}"


def read_snapshot() -> tuple[dict[str, Any], dict[int, dict[str, Any]], bytes]:
    raw = SNAPSHOT_PATH.read_bytes()
    if sha256_bytes(raw) != SNAPSHOT_SHA256:
        raise VerificationError("snapshot SHA-256 does not match the release constant")
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise VerificationError(f"snapshot is not valid JSON: {exc}") from exc
    comments = payload.get("comments")
    if not isinstance(comments, list):
        raise VerificationError("snapshot comments field is not a list")
    if payload.get("found") != 41 or len(comments) != 41:
        raise VerificationError("snapshot does not contain the expected 41 replies")
    by_id = {item.get("ID"): item for item in comments}
    if len(by_id) != len(comments) or None in by_id:
        raise VerificationError("snapshot comment IDs are missing or duplicated")
    return payload, by_id, raw


def verify_comment(comment_id: int, item: dict[str, Any]) -> None:
    expected = REQUIRED_COMMENTS[comment_id]
    observed_author = item.get("author", {}).get("name")
    if observed_author != expected["author"]:
        raise VerificationError(
            f"comment {comment_id} author mismatch: {observed_author!r}"
        )
    if item.get("date") != expected["date"]:
        raise VerificationError(f"comment {comment_id} timestamp mismatch")
    if item.get("URL") != comment_url(comment_id):
        raise VerificationError(f"comment {comment_id} permalink mismatch")
    text = normalize_html(item.get("content", ""))
    for needle in expected["needles"]:
        if needle not in text:
            raise VerificationError(
                f"comment {comment_id} lacks expected phrase: {needle!r}"
            )


def verify_local(
    *,
    paper_comment_ids: list[int],
    ecosystem: bool,
    paper_prefix_sha256: str | None,
) -> dict[str, Any]:
    payload, by_id, raw = read_snapshot()
    for comment_id in REQUIRED_COMMENTS:
        if comment_id not in by_id:
            raise VerificationError(f"snapshot lacks comment {comment_id}")
        verify_comment(comment_id, by_id[comment_id])

    sources = SOURCES_PATH.read_text(encoding="utf-8")
    paper = PAPER_PATH.read_text(encoding="utf-8")
    for comment_id in REQUIRED_COMMENTS:
        url = comment_url(comment_id)
        if url not in sources:
            raise VerificationError(f"SOURCES.md lacks {url}")
    if SNAPSHOT_PATH.name not in sources or "cache-volatile" not in sources:
        raise VerificationError("SOURCES.md lacks the authoritative snapshot warning")
    for comment_id in paper_comment_ids:
        url = comment_url(comment_id)
        if url not in paper:
            raise VerificationError(f"paper.tex lacks {url}")

    ecosystem_results: list[dict[str, Any]] = []
    if ecosystem:
        for source in ECOSYSTEM_SOURCES:
            comment = by_id.get(source["snapshot_comment"])
            if comment is None:
                raise VerificationError(
                    f"snapshot lacks ecosystem comment {source['snapshot_comment']}"
                )
            haystack = (
                comment.get("URL", "") + "\n" + comment.get("content", "")
            )
            if source["snapshot_url"] not in haystack:
                raise VerificationError(
                    f"snapshot does not bind {source['name']} to its cited URL"
                )
            if source["snapshot_url"] not in sources:
                raise VerificationError(
                    f"SOURCES.md lacks ecosystem source {source['snapshot_url']}"
                )
            ecosystem_results.append(
                {
                    "name": source["name"],
                    "snapshot_comment": source["snapshot_comment"],
                    "snapshot_url": source["snapshot_url"],
                    "status": "confirmed_in_committed_snapshot",
                }
            )

    if paper_prefix_sha256 is not None:
        marker = r"\begin{thebibliography}"
        if marker not in paper:
            raise VerificationError("paper.tex lacks a thebibliography marker")
        prefix = paper.split(marker, 1)[0].encode("utf-8")
        observed = sha256_bytes(prefix)
        if observed != paper_prefix_sha256:
            raise VerificationError(
                "manuscript content before the bibliography changed "
                f"({observed} != {paper_prefix_sha256})"
            )

    return {
        "status": "passed",
        "snapshot": {
            "path": SNAPSHOT_PATH.name,
            "sha256": sha256_bytes(raw),
            "bytes": len(raw),
            "found": payload["found"],
            "unique_comment_ids": len(by_id),
        },
        "required_comments": sorted(REQUIRED_COMMENTS),
        "paper_comment_permalinks": paper_comment_ids,
        "ecosystem": ecosystem_results,
        "paper_prefix_sha256": paper_prefix_sha256,
    }


def fetch(url: str) -> dict[str, Any]:
    request = Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urlopen(request, timeout=30) as response:
            body = response.read()
            return {
                "status": "fetched",
                "http_status": response.status,
                "effective_url": response.geturl(),
                "content_type": response.headers.get("Content-Type"),
                "bytes": len(body),
                "sha256": sha256_bytes(body),
                "_body": body,
            }
    except HTTPError as exc:
        return {
            "status": "not_found" if exc.code in {404, 410} else "http_error",
            "http_status": exc.code,
            "error": str(exc),
            "_body": b"",
        }
    except (URLError, TimeoutError, OSError) as exc:
        return {"status": "network_error", "error": str(exc), "_body": b""}


def public_fetch_record(result: dict[str, Any]) -> dict[str, Any]:
    return {key: value for key, value in result.items() if key != "_body"}


def compare_v11(
    snapshot_comment: dict[str, Any], live_comment: dict[str, Any]
) -> bool:
    return (
        live_comment.get("ID") == snapshot_comment.get("ID")
        and live_comment.get("author", {}).get("name")
        == snapshot_comment.get("author", {}).get("name")
        and live_comment.get("date") == snapshot_comment.get("date")
        and live_comment.get("URL") == snapshot_comment.get("URL")
        and normalize_html(live_comment.get("content", ""))
        == normalize_html(snapshot_comment.get("content", ""))
    )


def compare_v2(
    snapshot_comment: dict[str, Any], live_comment: dict[str, Any]
) -> bool:
    return (
        live_comment.get("id") == snapshot_comment.get("ID")
        and live_comment.get("author_name")
        == snapshot_comment.get("author", {}).get("name")
        and live_comment.get("link") == snapshot_comment.get("URL")
        and normalize_html(live_comment.get("content", {}).get("rendered", ""))
        == normalize_html(snapshot_comment.get("content", ""))
    )


def live_comment_routes(by_id: dict[int, dict[str, Any]]) -> dict[str, Any]:
    full = fetch(REPLIES_API)
    rendered = fetch(POST_URL)
    try:
        full_json = json.loads(full["_body"]) if full["status"] == "fetched" else {}
    except json.JSONDecodeError:
        full_json = {}
        full["status"] = "mismatch"
        full["error"] = "invalid JSON"
    live_full_by_id = {
        item.get("ID"): item for item in full_json.get("comments", [])
    }
    rendered_text = rendered["_body"].decode("utf-8", errors="replace")

    results: dict[str, Any] = {}
    failures: list[str] = []
    for comment_id, snapshot_comment in by_id.items():
        if comment_id not in REQUIRED_COMMENTS:
            continue
        route_results: dict[str, dict[str, Any]] = {}

        full_route = public_fetch_record(full)
        if full["status"] == "fetched":
            live_item = live_full_by_id.get(comment_id)
            if live_item is None:
                full_route["status"] = "not_found"
            elif compare_v11(snapshot_comment, live_item):
                full_route["status"] = "confirmed"
            else:
                full_route["status"] = "mismatch"
        route_results["full_replies_api"] = full_route

        v11 = fetch(
            "https://public-api.wordpress.com/rest/v1.1/sites/1217555/"
            f"comments/{comment_id}"
        )
        v11_route = public_fetch_record(v11)
        if v11["status"] == "fetched":
            try:
                v11_json = json.loads(v11["_body"])
            except json.JSONDecodeError:
                v11_route["status"] = "mismatch"
            else:
                v11_route["status"] = (
                    "confirmed"
                    if compare_v11(snapshot_comment, v11_json)
                    else "mismatch"
                )
        route_results["individual_v1_1_api"] = v11_route

        v2 = fetch(
            "https://public-api.wordpress.com/wp/v2/sites/1217555/"
            f"comments/{comment_id}"
        )
        v2_route = public_fetch_record(v2)
        if v2["status"] == "fetched":
            try:
                v2_json = json.loads(v2["_body"])
            except json.JSONDecodeError:
                v2_route["status"] = "mismatch"
            else:
                v2_route["status"] = (
                    "confirmed"
                    if compare_v2(snapshot_comment, v2_json)
                    else "mismatch"
                )
        route_results["individual_v2_api"] = v2_route

        rendered_route = public_fetch_record(rendered)
        if rendered["status"] == "fetched":
            rendered_route["status"] = (
                "confirmed"
                if f"comment-{comment_id}" in rendered_text
                else "not_found"
            )
        route_results["rendered_permalink"] = rendered_route

        reply_route = fetch(f"{POST_URL}?replytocom={comment_id}#respond")
        reply_text = reply_route["_body"].decode("utf-8", errors="replace")
        reply_public = public_fetch_record(reply_route)
        if reply_route["status"] == "fetched":
            reply_public["status"] = (
                "confirmed"
                if f"comment-{comment_id}" in reply_text
                else "not_found"
            )
        route_results["replytocom_route"] = reply_public

        statuses = [route["status"] for route in route_results.values()]
        api_statuses = [
            route_results[name]["status"]
            for name in (
                "full_replies_api",
                "individual_v1_1_api",
                "individual_v2_api",
            )
        ]
        mismatch = "mismatch" in statuses
        confirmations = statuses.count("confirmed")
        api_confirmations = api_statuses.count("confirmed")
        passed = not mismatch and confirmations >= 2 and api_confirmations >= 1
        escalated = passed and confirmations < len(statuses)
        if not passed:
            failures.append(f"comment {comment_id} failed live multi-route gate")
        results[str(comment_id)] = {
            "status": (
                "passed_with_multi_route_escalation"
                if escalated
                else "passed"
                if passed
                else "failed"
            ),
            "confirmations": confirmations,
            "api_confirmations": api_confirmations,
            "routes": route_results,
        }

    if failures:
        raise VerificationError("; ".join(failures))
    return results


def live_ecosystem_routes(by_id: dict[int, dict[str, Any]]) -> list[dict[str, Any]]:
    results: list[dict[str, Any]] = []
    failures: list[str] = []
    for source in ECOSYSTEM_SOURCES:
        snapshot_comment = by_id[source["snapshot_comment"]]
        snapshot_haystack = (
            snapshot_comment.get("URL", "")
            + "\n"
            + snapshot_comment.get("content", "")
        )
        snapshot_confirmed = source["snapshot_url"] in snapshot_haystack
        result = fetch(source["live_url"])
        public = public_fetch_record(result)
        if result["status"] == "fetched":
            body = result["_body"]
            if "sha256" in source:
                content_confirmed = sha256_bytes(body) == source["sha256"]
            else:
                text = body.decode("utf-8", errors="replace")
                content_confirmed = all(
                    needle in text for needle in source.get("needles", [])
                )
            if content_confirmed:
                status = "confirmed_live_and_snapshot"
            else:
                status = "mismatch"
                failures.append(f"{source['name']} live content mismatch")
        elif snapshot_confirmed:
            status = "live_unavailable_escalated_to_snapshot"
        else:
            status = "failed"
            failures.append(f"{source['name']} unavailable on all checked routes")
        results.append(
            {
                "name": source["name"],
                "status": status,
                "snapshot_comment": source["snapshot_comment"],
                "snapshot_url": source["snapshot_url"],
                "live_url": source["live_url"],
                "live": public,
            }
        )
    if failures:
        raise VerificationError("; ".join(failures))
    return results


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--paper-comment",
        action="append",
        type=int,
        default=[],
        help="comment ID whose permalink must appear in paper.tex",
    )
    parser.add_argument(
        "--paper-prefix-sha256",
        help="require this SHA-256 before the bibliography marker",
    )
    parser.add_argument(
        "--ecosystem",
        action="store_true",
        help="check the requested contemporaneous ecosystem sources",
    )
    parser.add_argument(
        "--live",
        action="store_true",
        help="perform release-time live multi-route checks",
    )
    parser.add_argument(
        "--receipt",
        type=Path,
        help="write a JSON receipt (required with --live)",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.live and args.receipt is None:
        raise VerificationError("--live requires --receipt")
    local = verify_local(
        paper_comment_ids=args.paper_comment,
        ecosystem=args.ecosystem,
        paper_prefix_sha256=args.paper_prefix_sha256,
    )
    receipt: dict[str, Any] = {
        "schema_version": 1,
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "repository": ROOT.name,
        "offline": local,
        "live_network_used": args.live,
    }
    if args.live:
        _, by_id, _ = read_snapshot()
        receipt["live_wordpress"] = live_comment_routes(by_id)
        receipt["live_ecosystem"] = (
            live_ecosystem_routes(by_id) if args.ecosystem else []
        )
        receipt["status"] = "passed"
        args.receipt.write_text(
            json.dumps(receipt, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        print(f"citation live gate: passed; receipt={args.receipt}")
    else:
        receipt["status"] = "passed"
        print(
            "citation snapshot gate: passed; "
            f"sha256={local['snapshot']['sha256']}; "
            f"comments={len(local['required_comments'])}"
        )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (VerificationError, OSError) as exc:
        print(f"citation verification failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
