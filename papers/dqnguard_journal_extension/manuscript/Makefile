MAIN=main
OUT=build

.PHONY: all manuscript assets hero watch clean distclean

all: manuscript

assets:
	python3 ../tables/make_final_tables.py
	@test -s ../figures/hero_dqnguard_geometry_pipeline_v4.pdf
	@test -s ../figures/fig02_surrogate_dependence.pdf
	@test -s ../figures/fig03_geometry_adaptive_regime.pdf
	@test -s ../figures/fig04_residual_risk.pdf

hero:
	cd ../figures && pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error hero_dqnguard_geometry_pipeline_v4.tex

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
