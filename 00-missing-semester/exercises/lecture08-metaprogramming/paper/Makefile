paper.pdf: paper.tex plot-data.png
	pdflatex -interaction=nonstopmode paper.tex

plot-%.png: %.dat plot.py
	./plot.py -i $*.dat -o $@

# clean is not a file: declare it phony or make would skip it
# once a file named "clean" exists. Only remove rebuildable outputs;
# tracked sources (git ls-files) are never touched.
.PHONY: clean
clean:
	rm -f paper.pdf plot-data.png paper.aux paper.log
