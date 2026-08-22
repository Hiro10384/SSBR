# Mechanical Domain Rules

## Scope

Capture direct evidence for:

- tensile strength, tear strength, elongation at break, Shore hardness;
- stress/modulus at declared strain and compression/permanent set;
- DMA storage/loss modulus, tan delta, temperature/frequency/strain conditions;
- Payne effect, delta G prime, low/high-strain modulus and filler-network decay;
- bound rubber only when the source explicitly connects it to mechanical or
  filler-network interpretation.

## Source Priority

1. Reported table value with test condition.
2. Explicit numerical result in prose.
3. Figure caption or axis-independent author conclusion.
4. Graph-only mention: method/qualitative conclusion may be retained, but graph
   values remain `null` and evidence status is `figure_only`.

ASTM/ISO method numbers alone establish method, not result availability.

## Interpretation Boundaries

- Lower Payne effect can support weaker filler-filler networking or improved
  dispersion only when the compared samples, strain range, and author
  interpretation are present.
- `tan delta at 0 C` and `tan delta at 60 C` are tire-performance proxies, not
  direct wet-grip or rolling-resistance measurements.
- A higher tensile strength is not automatically a better global formulation;
  report elongation, hardness, hysteresis, and tested trade-offs when available.
- For patents, distinguish prophetic examples from measured examples.
- For theses, preserve chapter/table/page identity when duplicate sample labels
  occur in different studies.

## Required Structured Sections

`methods`, `static_properties`, `dynamic_properties`, `payne_effect`,
`comparisons`, `interpretation`, `limitations`, and `evidence`.

