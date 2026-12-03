# Public CV

`cv-public.tex` is the website edition of the December 2, 2026 application CV.
Under-review publications and their project descriptions are omitted; the private
application files are not modified. This directory is excluded from Jekyll output.

Build in a temporary directory, inspect every PDF page, then copy the result to
`cv/cv.pdf`:

```sh
cv_build_dir=$(mktemp -d /tmp/public-cv.XXXXXX)
latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir="$cv_build_dir" docs/cv-public.tex
pdftoppm -scale-to 1600 -png "$cv_build_dir/cv-public.pdf" "$cv_build_dir/page"
# After checking layout, extracted text, and link destinations:
cp "$cv_build_dir/cv-public.pdf" cv/cv.pdf
```

The source preserves the supplied CV's author notation. Website author markers
remain those independently verified against publication sources.
