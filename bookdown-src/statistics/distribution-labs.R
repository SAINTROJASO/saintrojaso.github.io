# Embed offline, self-contained HTML labs in Bookdown. No Shiny server required.
# Keep this file and the labs/ directory beside index.Rmd.
distribution_lab <- function(id, mode = c("shape", "prob", "sample", "relationship", "map"), height = NULL) {
  mode <- match.arg(mode)
  if (!grepl("^[a-z0-9-]+$", id)) stop("Invalid lab ID")
  template <- paste(readLines("labs/lab-template.html", warn = FALSE, encoding = "UTF-8"), collapse = "\n")
  data <- paste(readLines(file.path("labs", paste0(id, ".json")), warn = FALSE, encoding = "UTF-8"), collapse = "\n")
  # fixed substitution with split/paste preserves JSON escapes and Unicode.
  template <- paste(strsplit(template, "__DATA__", fixed = TRUE)[[1]], collapse = data)
  template <- paste(strsplit(template, "__MODE__", fixed = TRUE)[[1]], collapse = mode)
  if (is.null(height)) height <- switch(mode, shape = 650, prob = 760, sample = 735, relationship = 600, map = 885)
  if (knitr::is_html_output()) {
    html <- sprintf('<iframe title="%s %s interactive visualization" sandbox="allow-scripts" loading="lazy" style="width:100%%;height:%dpx;border:0;display:block;" srcdoc="%s"></iframe>',
                    id, mode, height, htmltools::htmlEscape(template, attribute = TRUE))
    knitr::asis_output(html)
  } else {
    knitr::asis_output(paste0("*Interactive lab: ", id, " (", mode, "). Available in the HTML edition.*"))
  }
}
