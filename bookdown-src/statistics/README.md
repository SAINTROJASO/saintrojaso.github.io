# Probability Distributions for Scientific Modeling — revised Bookdown source

This package replaces the previous probability-distribution chapters with a concept-led, connected text. It retains the seven parts, original chapter filenames, author attribution, Bookdown configuration, and the output path `../../tutorials/statistics`. The standard normal is a fixed member of the normal family, so the unit contains 16 distribution chapters (15 distinct families) and one introduction, plus `index.Rmd`.

## Integrate into your existing project

1. Back up your project or commit the current version in Git. Extract this ZIP into a temporary folder.
2. Copy all 18 `.Rmd` files and `_bookdown.yml` into the existing Bookdown source folder (where `index.Rmd` currently resides). If you have edited your existing YAML since the upload, merge the supplied `rmd_files` list instead of overwriting it.
3. **Copy `distribution-labs.R` and the complete `labs/` directory as well.** The `.Rmd` files rely on them. They are build-time sources, not optional assets. The `tools/` folder is optional for ordinary rendering; it is included for regenerating the numerical grids.
4. In RStudio, set the working directory to the Bookdown source folder and run:

```r
install.packages(c("bookdown", "rmarkdown", "knitr", "htmltools")) # only if needed
bookdown::serve_book(daemon = TRUE)
```

To render the published HTML book, use your existing output configuration or, for GitBook format, `bookdown::render_book("index.Rmd", "bookdown::gitbook")`. Do not change the output path unless you intend to change the publication location. Review the generated HTML before committing it to GitHub Pages.

## Interactive design

The interactive panels use self-contained, sandboxed HTML embedded in the compiled HTML via `srcdoc`. No Shiny server, CDN or JavaScript package is required. Parameter sliders have clearly defined steps; probability cutoffs use precomputed numerical grids and labels are rounded for display. Density and CDF values are calculated using SciPy's statistical distributions; the simulations use local browser pseudorandom draws. The graphs indicate when the displayed range omits tail probability. Extreme endpoint densities are omitted rather than shown as finite masses. All sample data are synthetic.

The 75 lab placements include the distribution relationship map, parameter explorers, exact/interval/tail probability controls, CDF views, resampling with selectable sample size, and relationship comparisons (some are revisited in connected chapters). The normal-to-standard-normal transformation replaces a redundant parameter slider in the fixed standard-normal chapter. This unit describes distributions; it does not introduce a full regression or dynamic modeling curriculum. Brief estimation and R examples are included as bridges to later work.

For non-HTML output formats, the interactive panels are replaced by short text notices. In HTML, the iframe defaults to a fixed height and can scroll if the viewer is narrow.

## Regenerating the numerical data (optional)

Run from any directory using Python 3 with NumPy and SciPy installed:

```bash
python tools/build_book.py
python tools/relationships.py
```

The second script builds relationship and map JSON files; `labs/lab-template.html` contains the shared visual interface. This approach separates the prose from the interactive implementation and makes future changes reusable across chapters.

## Verification and limitations

All uploaded chapters and configuration were reviewed and rewritten. The browser implementation was exercised in Chromium for all distribution modes, relation explorers and the interactive map, including parameter changes, event selection, CDF switching, resampling, resets and sandboxed iframe embedding. The JSON data were checked for consistent lengths, valid probabilities, monotone CDFs and default settings. The `.Rmd` chunk IDs and all lab references were checked. R is not available in the authoring environment, so a complete Bookdown render has not been executed. The R snippets for learners are examples to run in RStudio and are deliberately not executed during book rendering. The current publication site's CSS and GitBook configuration may affect the final layout; preview locally before publishing.
