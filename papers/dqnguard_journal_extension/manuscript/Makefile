MAIN=main
OUT=build

FIG_SCRIPTS= \
	../figures/make_f01_dqnguard_allseed_ts_uf1.py \
	../figures/make_f02_three_method_allseed_ts_uf1.py \
	../figures/make_f03_overall_120_method_comparison.py \
	../figures/make_f04_selector_progression.py \
	../figures/make_f05_bc_gate_explanation.py \
	../figures/make_f06_per_target_bc_gate.py \
	../figures/make_f07_selector_regret_rank.py \
	../figures/make_f08_seed_responsiveness_choice_grid.py

.PHONY: all manuscript assets hero watch clean distclean

all: manuscript

assets:
	@for script in $(FIG_SCRIPTS); do python3 $$script; done
	python3 ../tables/make_core_tables.py

hero:
	cd ../../milcom2026/figures/hero_figure && pdflatex -interaction=nonstopmode hero_dqnguard_pipeline_s22_tikz.tex

manuscript:
	mkdir -p $(OUT)
	latexmk -pdf -interaction=nonstopmode -file-line-error -synctex=1 -outdir=$(OUT) $(MAIN).tex

watch:
	mkdir -p $(OUT)
	latexmk -pdf -pvc -view=none -interaction=nonstopmode -file-line-error -synctex=1 -outdir=$(OUT) $(MAIN).tex

clean:
	latexmk -C -outdir=$(OUT) $(MAIN).tex || true

distclean: clean
	rm -rf $(OUT)
