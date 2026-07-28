# SPDX-License-Identifier: CC0-1.0

PYTHON ?= python3
LATEXMK ?= latexmk
QPDF ?= qpdf
TECTONIC ?= tectonic
SHA256 ?= shasum -a 256

.PHONY: all pdf pdf-tectonic check-pdf verify verify-normal verify-optimized \
	verify-controls verify-citations citation-live verify-manifest clean

TEX := paper.tex
BUILD_DIR := build
GENERATED_DIR := $(BUILD_DIR)/generated
VERIFY := verify_paper.py
EXPECTED := verification_output.txt
CONTROL := test_controls.py
CONTROL_EXPECTED := negative_control_output.txt
CITATION_VERIFY := verify_citation_snapshot.py
CLAIM_PREFIX_SHA256 := f45aff52c706ebde27fc935ccc48701f63950bfbe57ea0ca483b332f2a417b1a
CSV_FILES := quadratic_cubic_census_summary.csv \
	quadratic_cubic_census_distribution.csv \
	tangent_simple_root_statistics.csv

all: verify pdf check-pdf

$(BUILD_DIR):
	mkdir -p $(BUILD_DIR)

$(GENERATED_DIR): | $(BUILD_DIR)
	mkdir -p $(GENERATED_DIR)

verify: verify-normal verify-optimized verify-controls verify-citations verify-manifest

verify-normal: | $(GENERATED_DIR)
	$(PYTHON) $(VERIFY) --output-dir $(GENERATED_DIR) > $(BUILD_DIR)/verification_output.txt
	diff -u $(EXPECTED) $(BUILD_DIR)/verification_output.txt
	@for file in $(CSV_FILES); do cmp "$$file" "$(GENERATED_DIR)/$$file"; done
	cat $(BUILD_DIR)/verification_output.txt

verify-optimized: | $(GENERATED_DIR)
	@if $(PYTHON) -O $(VERIFY) --output-dir $(GENERATED_DIR) > $(BUILD_DIR)/optimized_output.txt 2>&1; then \
		echo "optimized verifier unexpectedly succeeded"; \
		exit 1; \
	fi
	grep -q "verification is disabled by Python -O" $(BUILD_DIR)/optimized_output.txt
	@echo "Optimized mode failed closed as required."

verify-controls: | $(BUILD_DIR)
	$(PYTHON) $(CONTROL) > $(BUILD_DIR)/negative_control_output.txt
	diff -u $(CONTROL_EXPECTED) $(BUILD_DIR)/negative_control_output.txt
	cat $(BUILD_DIR)/negative_control_output.txt

verify-citations:
	$(PYTHON) $(CITATION_VERIFY) --ecosystem \
		--paper-comment 27960 --paper-comment 27965 --paper-comment 27968 \
		--paper-prefix-sha256 $(CLAIM_PREFIX_SHA256)

citation-live:
	$(PYTHON) $(CITATION_VERIFY) --ecosystem --live \
		--paper-comment 27960 --paper-comment 27965 --paper-comment 27968 \
		--paper-prefix-sha256 $(CLAIM_PREFIX_SHA256) \
		--receipt citation_verification_receipt.json

verify-manifest:
	$(SHA256) -c MANIFEST.sha256

pdf: | $(BUILD_DIR)
	$(LATEXMK) -pdf -interaction=nonstopmode -halt-on-error -outdir=$(BUILD_DIR) $(TEX)

pdf-tectonic: | $(BUILD_DIR)
	$(TECTONIC) -X compile --outdir $(BUILD_DIR) --outfmt pdf --print --untrusted $(TEX)

check-pdf: pdf
	$(QPDF) --check $(BUILD_DIR)/paper.pdf

clean:
	$(LATEXMK) -C -outdir=$(BUILD_DIR) $(TEX)
	rm -f $(BUILD_DIR)/verification_output.txt
	rm -f $(BUILD_DIR)/optimized_output.txt
	rm -f $(BUILD_DIR)/negative_control_output.txt
	rm -f $(GENERATED_DIR)/quadratic_cubic_census_summary.csv
	rm -f $(GENERATED_DIR)/quadratic_cubic_census_distribution.csv
	rm -f $(GENERATED_DIR)/tangent_simple_root_statistics.csv
	rmdir $(GENERATED_DIR) $(BUILD_DIR) 2>/dev/null || true
