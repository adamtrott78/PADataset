MAIN=main
OUT=build

.PHONY: all manuscript assets hero watch clean distclean

all: manuscript

assets:
	python3 ../figures/make_f01_dqnguard_allseed_ts_uf1.py
	python3 ../figures/make_f02_comparator_directional_uf1.py
	python3 ../figures/make_f05_geometry_adaptive_regime.py
	python3 ../figures/make_f06_residual_risk_matrix.py
	python3 ../figures/make_f07_selector_regret.py
	python3 ../tables/make_core_tables.py
	cd ../figures && pdflatex -interaction=nonstopmode -halt-on-error hero_dqnguard_geometry_pipeline.tex

hero:
	cd ../figures && pdflatex -interaction=nonstopmode -halt-on-error hero_dqnguard_geometry_pipeline.tex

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
