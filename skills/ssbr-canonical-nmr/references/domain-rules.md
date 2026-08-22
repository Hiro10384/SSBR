# NMR Domain Rules

## Scope

Capture:

- nucleus and experiment type (for example 1H, 13C, 29Si, solid-state);
- instrument frequency, solvent, temperature, reference and pulse conditions;
- explicit chemical shifts and author-assigned structures;
- styrene/vinyl/cis/trans content when NMR-derived;
- end-functionalization, grafting, epoxidation, silane reaction, or other
  conversion only with the stated calculation;
- low-field relaxation or crosslink-density results in a separate subsection.

## Source Priority

1. Table or explicit numerical prose with assignment.
2. Equation-supported calculation and declared integrals.
3. Figure caption/direct interpretation.
4. Figure-only spectrum without readable values: method and qualitative author
   conclusion only.

## Interpretation Boundaries

- Similar spectra do not establish identical composition unless the source
  states and supports it.
- A disappearing peak supports reaction only within the source's assignment and
  controls.
- Do not calculate functionalization degree unless every required integral and
  equation term is explicitly available.
- For patents, separate analyzed examples from claimed structures.
- For theses, retain chapter and sample context for repeated spectrum labels.

## Required Structured Sections

`methods`, `spectral_assignments`, `quantitative_results`,
`relaxation_or_crosslink`, `interpretation`, `limitations`, and `evidence`.

