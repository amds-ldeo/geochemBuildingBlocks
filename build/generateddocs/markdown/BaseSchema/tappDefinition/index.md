
# Technique-Aligned Protocol Profile (TAPP) Definition (Schema)

`ogch.BaseSchema.tappDefinition` *v0.3*

A registered Technique-Aligned Protocol Profile (TAPP) definition modeled as cdi:Activity + schema:Action + ada:TAPPDefinition + bios:LabProtocol. TAPP identity (name, technique, instrument, location, target material) at top level. Standard workflow encoded in schema:actionProcess as a schema:HowTo with ordered cdi:Activity + schema:Action steps. Each workflow step carries its own parameters, reagents, instruments. Uses bios:computationalTool for software, bios:reagent for reference materials, dqv:hasQualityMeasurement for quality metrics, ada:fieldScope (method/session/element) for parameter lifecycle.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# Technique-Aligned Protocol Profile (TAPP) Definition v3

A registered TAPP definition modeled as a plan: `prov:Plan` + `schema:Action` + `ada:TAPPDefinition` + `bios:LabProtocol` + `schema:HowTo`. Its standard workflow is encoded in `schema:actionProcess`. An analysis event links the TAPP it followed with `schema:actionProcess {"@id": <tapp>}`, or with `schema:isBasedOn` on its own inline workflow; `schema:HowTo` is what makes the TAPP a valid value there.

## Changes 2026-11-11 (the CDIF activity-used-resources change)

- **Root type**: `schema:HowTo` added, `cdi:Activity` dropped (no TAPP carries a DDI-CDI process property, and in DDI-CDI the class names a run, not a plan).
- **Resources**: the instruments, computational tools and reagents a plan prescribes are all items of `schema:instrument` — always an array — told apart by the Wikidata kind term in `schema:additionalType` (`https://www.wikidata.org/entity/Q3099911` instrument, `…/Q7397` software, `…/Q2356542` reagent), which selects the shape (`$defs/PlanResource`). The direct `bios:computationalTool` / `bios:reagent` properties are closed off.
- **Steps**: typed `schema:Action` + `schema:HowToStep`; their tools and reagents are `schema:instrument` items too, and their inputs are `schema:object` (was `prov:used`).

## Changes from v2 (formerly "methodDefinition")

- **Renamed**: was "methodDefinition" (`ada:MethodDefinition`); now "tappDefinition" (`ada:TAPPDefinition`). Lives under `_sources/techniqueProtocols/`.
- **Root type**: `cdi:Activity` + `schema:Action` + `ada:TAPPDefinition` + `bios:LabProtocol` (replaced `schema:HowTo` at root; `schema:HowTo` came back, and `cdi:Activity` went, on 2026-11-11)
- **Target material**: `schema:object` carries the material(s) the TAPP analyses (e.g. silicate glass, olivine)
- **TAPP author**: `schema:agent` replaces `schema:creator`
- **Workflow**: `schema:actionProcess` holds a `schema:HowTo` with ordered steps
- **Sample preparation**: now a workflow step, not a separate property
- **Parameters distributed**: step-specific parameters live on their workflow steps; only TAPP-wide parameters remain at top level

## Structure

### TAPP identity (top level)
- `schema:name`, `schema:identifier`, `schema:version`, `schema:datePublished`
- `schema:measurementTechnique` — DefinedTerm from controlled vocabulary
- `schema:object` — target material(s) as DefinedTerm or text
- `schema:instrument` — the instruments (with manufacturer, model, sub-components), the software tools and the reference materials used across the TAPP, one array told apart by kind
- `schema:location` — laboratory/facility
- `schema:agent` — TAPP author (person or organisation)

### Standard workflow (`schema:actionProcess`)
A `schema:HowTo` containing `schema:step` — an ordered array of `schema:Action` + `schema:HowToStep` items. Typical steps:

1. **Sample preparation** (`bios:LabProcess`) — mounting, polishing, coating
2. **Instrument calibration** — primary/secondary standards, spectrometer setup
3. **Data acquisition** — beam conditions, per-element parameters (linked to `ada:targetSpeciesTemplate`)
4. **Data processing** — matrix correction, TDI, blank/normalization corrections
5. **Quality control** — drift monitoring, precision/accuracy assessment

Each workflow step can carry:
- `schema:additionalProperty` — typed step parameters (MethodParameter shape: scope, fieldScope, tier)
- `schema:instrument` — step-specific equipment, software, standards and materials (kind items, or `{@id}` references)
- `schema:object` / `schema:result` — input/output chaining
- `schema:actionProcess` — nested sub-workflow
- `dqv:hasQualityMeasurement` — step-specific quality metrics

### Per-analyte parameters (`ada:targetSpeciesTemplate`)
Unchanged from v1/v2. Defines columns and default rows for the element table.

### Quality metrics (`dqv:hasQualityMeasurement`)
TAPP-level quality metrics using CDIF qualityMeasure building block. Step-specific metrics can also appear on workflow steps.

## Dependencies

- [instrument](../../geochemProperties/instrument/) — instrument specification
- [laboratory](../../geochemProperties/laboratory/) — laboratory/facility
- CDIF [definedTerm](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/_sources/schemaorgProperties/definedTerm/) — technique, target material
- CDIF [identifier](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/_sources/schemaorgProperties/identifier/) — TAPP DOI
- CDIF [person](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/_sources/schemaorgProperties/person/) — TAPP author
- CDIF [labeledLink](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/_sources/schemaorgProperties/labeledLink/) — TAPP references
- CDIF [monetaryGrant](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/_sources/schemaorgProperties/monetaryGrant/) — funding
- CDIF [qualityMeasure](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/_sources/qualityProperties/qualityMeasure/) — quality metrics
- CDIF [bioschemasProperties](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/_sources/bioschemasProperties/cdifBioschemasProperties/) — Bioschemas vocabulary
- DDI-CDI [Activity](https://docs.ddialliance.org/DDI-CDI/1.0/model/FieldLevelDocumentation/DDICDILibrary/Classes/Process/Activity.html) — activity model

## Examples

### EPMA TAPP Definition Example (Concord glass)
Electron Microprobe Analysis TAPP definition for CU tephra glass,
modeled as a prov:Plan + schema:Action + schema:HowTo. Workflow in schema:actionProcess
with 5 ordered steps: sample preparation, calibration, WDS acquisition,
data processing, and quality control. Each step carries its own
parameters, reagents, and quality measurements.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "ada": "https://ada.astromat.org/metadata/",
    "ex": "https://example.org/",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "bios": "https://bioschemas.org/",
    "dqv": "http://www.w3.org/ns/dqv#",
    "prov": "http://www.w3.org/ns/prov#",
    "skos": "http://www.w3.org/2004/02/skos/core#"
  },
  "@id": "https://registry.onegeochemistry.org/methods/concord-glass-v1-0-6",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "CU routine tephra glass version 1.0 with 6nA",
  "schema:version": "1.0.6",
  "schema:datePublished": "2011-10-20",
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "EPMA-WDS",
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques"
    }
  ],
  "schema:object": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "silicate glass",
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/materials"
    }
  ],
  "schema:instrument": [
    {
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "ARL SEMQ",
      "schema:additionalType": [
        {
          "@id": "ada:EPMAInstrument"
        },
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "schema:manufacturer": {
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "ARL"
      },
      "schema:model": {
        "@type": [
          "schema:ProductModel"
        ],
        "schema:name": "SEMQ"
      },
      "schema:hasPart": [
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "WDS Spectrometer",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "WDS Spectrometer Array",
          "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
          "@id": "ex:concord-glass-v1-0-6/instrument/ada-EPMAInstrument/part/WDS-Spectrometer"
        }
      ],
      "@id": "ex:concord-glass-v1-0-6/instrument/ada-EPMAInstrument"
    },
    {
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:name": "Probe for EPMA",
      "schema:version": "9.6.4",
      "ada:toolRole": "acquisition",
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "Concord University, Athens, West Virginia, USA"
  },
  "schema:agent": {
    "@type": [
      "schema:Organization"
    ],
    "schema:name": "Concord University"
  },
  "ada:methodParameters": [
    {
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:name": "Additional Notes",
      "schema:valueName": "additionalNotes",
      "ada:fieldScope": "method",
      "ada:category": "General",
      "ada:dataType": "string",
      "schema:readonlyValue": true,
      "schema:valueRequired": false,
      "schema:defaultValue": "Water by difference included in x-ray matrix corrections for improved accuracy on hydrated glasses; offline multi-standard blank correction; offline standards-based normalization",
      "ada:tier": "O"
    }
  ],
  "schema:actionProcess": {
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "EPMA WDS tephra glass analytical workflow",
    "schema:step": [
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Sample preparation",
        "schema:position": 1,
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:description": "Tephra glass grains mounted, polished, and carbon coated for EPMA.",
        "schema:result": {
          "@id": "#preparedMount"
        },
        "schema:instrument": [
          {
            "@type": [
              "schema:ChemicalSubstance"
            ],
            "schema:name": "Carbon",
            "ada:reagentRole": "coatingMaterial",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          }
        ]
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Instrument calibration",
        "schema:position": 2,
        "schema:description": "Calibrate WDS spectrometers on primary standards. Verify on secondary standards at start and end of session.",
        "schema:object": {
          "@id": "#preparedMount"
        },
        "schema:instrument": [
          {
            "@type": [
              "schema:ChemicalSubstance"
            ],
            "schema:name": "Albite",
            "ada:reagentRole": "primaryStandard",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:ChemicalSubstance"
            ],
            "schema:name": "Kaersutite amphibole",
            "ada:reagentRole": "primaryStandard",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:DefinedTerm"
            ],
            "schema:name": "Lipari obsidian ID3506",
            "ada:reagentRole": "secondaryStandard",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:DefinedTerm"
            ],
            "schema:name": "USGS BHVO-2g",
            "ada:reagentRole": "secondaryStandard",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:DefinedTerm"
            ],
            "schema:name": "USGS NKT-1g",
            "ada:reagentRole": "secondaryStandard",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          }
        ]
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "WDS data acquisition",
        "schema:position": 3,
        "schema:description": "Quantitative WDS analysis at 15 kV / 6 nA. Si, Al, Na acquired first to minimize beam damage with TDI correction.",
        "schema:additionalProperty": [
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Accelerating Voltage",
            "schema:valueName": "acceleratingVoltage",
            "ada:fieldScope": "method",
            "ada:category": "Beam Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": true,
            "schema:valueRequired": true,
            "schema:defaultValue": 15,
            "schema:unitText": "kV",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Beam Current",
            "schema:valueName": "beamCurrent",
            "ada:fieldScope": "method",
            "ada:category": "Beam Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": true,
            "schema:valueRequired": true,
            "schema:defaultValue": 6,
            "schema:minValue": 1,
            "schema:maxValue": 200,
            "schema:unitText": "nA",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Beam Diameter",
            "schema:valueName": "beamDiameter",
            "ada:fieldScope": "session",
            "ada:category": "Beam Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": 10,
            "schema:minValue": 0,
            "schema:maxValue": 50,
            "schema:unitText": "um",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Beam Damage Minimization",
            "schema:valueName": "beamDamageMinimization",
            "schema:inDefinedTermSet": {
              "@id": "https://vocab.onegeochemistry.org/epma/beam-damage-methods"
            },
            "ada:fieldScope": "method",
            "ada:category": "Beam Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": true,
            "schema:valueRequired": false,
            "schema:defaultValue": "Si, Al, Na acquired first; 6-7 time intervals for TDI correction",
            "ada:tier": "R"
          }
        ],
        "schema:result": {
          "@id": "#rawAnalyses"
        }
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:position": 4,
        "schema:description": "Matrix correction, blank correction, and standards-based normalization using Probe for EPMA.",
        "schema:object": {
          "@id": "#rawAnalyses"
        },
        "schema:additionalProperty": [
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Matrix Correction Model",
            "schema:valueName": "matrixCorrectionModel",
            "schema:propertyID": [
              {
                "@id": "https://vocab.onegeochemistry.org/epma/matrix-correction"
              }
            ],
            "schema:inDefinedTermSet": {
              "@id": "https://vocab.onegeochemistry.org/epma/matrix-correction-models"
            },
            "ada:fieldScope": "method",
            "ada:category": "Data Processing",
            "ada:dataType": "string",
            "schema:readonlyValue": true,
            "schema:valueRequired": true,
            "schema:defaultValue": "Armstrong/Packwood-Brown 1981 MAS Phi(pz) with CITZMU MACs",
            "ada:tier": "M"
          }
        ],
        "schema:result": {
          "@id": "#quantifiedResults"
        },
        "schema:instrument": [
          {
            "@type": [
              "schema:SoftwareApplication"
            ],
            "schema:name": "Probe for EPMA",
            "schema:version": "9.6.4",
            "ada:toolRole": "dataReduction",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q7397"
              }
            ]
          }
        ]
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Quality control",
        "schema:position": 5,
        "schema:description": "Secondary standards analysed at start and end of every session. Drift correction by interpolation of primary standard calibrations.",
        "schema:object": {
          "@id": "#quantifiedResults"
        },
        "schema:additionalProperty": [
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Drift Correction",
            "schema:valueName": "driftCorrection",
            "ada:fieldScope": "session",
            "ada:category": "Quality Control",
            "ada:dataType": "string",
            "schema:readonlyValue": false,
            "schema:valueRequired": false,
            "schema:defaultValue": "Primary reference materials at start/end of session; calibration interpolated",
            "ada:tier": "R"
          }
        ],
        "dqv:hasQualityMeasurement": [
          {
            "@type": [
              "dqv:QualityMeasurement"
            ],
            "dqv:isMeasurementOf": "analytical precision (1-sigma)",
            "dqv:value": "Reported per element on secondary standards; see relatedLink publications"
          }
        ]
      }
    ]
  },
  "ada:targetSpeciesTemplate": {
    "ada:targetSpeciesColumns": [
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Analysed Oxide/Element",
        "schema:valueName": "targetSpecies",
        "schema:description": "Each row in the analyte table identifies the analyzed constituent for that row (e.g. an oxide, element, or isotope). In the long run, values should come from a DefinedTermSet; for now they are strings.",
        "ada:dataType": "string",
        "schema:readonlyValue": true,
        "schema:valueRequired": true,
        "ada:tier": "M",
        "ada:cdifPropertyPath": "#/schema:variableMeasured/schema:name"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Beam Current (nA)",
        "schema:valueName": "beamCurrent",
        "ada:dataType": "number",
        "schema:valueRequired": true,
        "schema:minValue": 1,
        "schema:maxValue": 200,
        "schema:unitText": "nA",
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Spectrometer",
        "schema:valueName": "spectrometer",
        "ada:dataType": "string",
        "schema:valueRequired": false,
        "ada:tier": "R"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Sequence",
        "schema:valueName": "sequence",
        "ada:dataType": "integer",
        "schema:valueRequired": false,
        "ada:tier": "R"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Diffracting Crystal",
        "schema:valueName": "diffractingCrystal",
        "schema:inDefinedTermSet": {
          "@id": "https://vocab.onegeochemistry.org/epma/diffracting-crystals"
        },
        "ada:dataType": "string",
        "schema:valueRequired": true,
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Detector Type",
        "schema:valueName": "detectorType",
        "ada:dataType": "string",
        "schema:valueRequired": false,
        "ada:tier": "R",
        "schema:inDefinedTermSet": {
          "@type": "schema:DefinedTermSet",
          "schema:hasDefinedTerm": [
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "xenon",
              "schema:name": "xenon"
            },
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "P-10",
              "schema:name": "P-10"
            },
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "SDD",
              "schema:name": "SDD"
            },
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "Si(Li)",
              "schema:name": "Si(Li)"
            },
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "Other",
              "schema:name": "Other"
            }
          ],
          "schema:name": "Detector Type vocabulary"
        }
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "X-ray Line",
        "schema:valueName": "xrayLine",
        "schema:inDefinedTermSet": {
          "@id": "https://vocab.onegeochemistry.org/epma/xray-lines"
        },
        "ada:dataType": "string",
        "schema:valueRequired": true,
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Peak Counting Time (s)",
        "schema:valueName": "peakCountingTime",
        "ada:dataType": "number",
        "schema:valueRequired": true,
        "schema:minValue": 1,
        "schema:unitText": "seconds",
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Background Method",
        "schema:valueName": "backgroundMethod",
        "schema:inDefinedTermSet": {
          "@id": "https://vocab.onegeochemistry.org/epma/background-methods"
        },
        "ada:dataType": "string",
        "schema:valueRequired": true,
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Background Counting Time (s)",
        "schema:valueName": "backgroundCountingTime",
        "ada:dataType": "number",
        "schema:valueRequired": true,
        "schema:minValue": 1,
        "schema:unitText": "seconds",
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "WDS PHA Setting",
        "schema:valueName": "phaSettings",
        "ada:dataType": "string",
        "schema:valueRequired": false,
        "ada:tier": "R",
        "schema:inDefinedTermSet": {
          "@type": "schema:DefinedTermSet",
          "schema:hasDefinedTerm": [
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "Integral",
              "schema:name": "Integral"
            },
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "Differential",
              "schema:name": "Differential"
            }
          ],
          "schema:name": "WDS PHA Setting vocabulary"
        }
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Calibration Standard Name",
        "schema:valueName": "calibrationStandardName",
        "ada:dataType": "string",
        "schema:valueRequired": true,
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Normalization Method",
        "schema:valueName": "normalizationMethod",
        "ada:dataType": "string",
        "schema:valueRequired": false,
        "ada:tier": "O"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Normalization Standards",
        "schema:valueName": "normalizationStandards",
        "ada:dataType": "string",
        "schema:valueRequired": false,
        "ada:tier": "O"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Detection Limit",
        "schema:valueName": "detectionLimit",
        "ada:dataType": "number",
        "schema:valueRequired": false,
        "ada:tier": "R"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Detection Limit Unit",
        "schema:valueName": "detectionLimitUnit",
        "ada:dataType": "string",
        "schema:valueRequired": false,
        "ada:tier": "R"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Detection Limit Method",
        "schema:valueName": "detectionLimitMethod",
        "ada:dataType": "string",
        "schema:valueRequired": false,
        "ada:tier": "R"
      }
    ],
    "ada:defaultTargetSpecies": [
      "SiO2",
      "TiO2"
    ]
  }
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "ada": "https://ada.astromat.org/metadata/",
      "schema": "http://schema.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "dqv": "http://www.w3.org/ns/dqv#",
      "prov": "http://www.w3.org/ns/prov#"
    },
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/tappDefinition/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ada": "https://ada.astromat.org/metadata/",
      "ex": "https://example.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "dqv": "http://www.w3.org/ns/dqv#",
      "prov": "http://www.w3.org/ns/prov#",
      "skos": "http://www.w3.org/2004/02/skos/core#"
    }
  ],
  "@id": "https://registry.onegeochemistry.org/methods/concord-glass-v1-0-6",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "CU routine tephra glass version 1.0 with 6nA",
  "schema:version": "1.0.6",
  "schema:datePublished": "2011-10-20",
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "EPMA-WDS",
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques"
    }
  ],
  "schema:object": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "silicate glass",
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/materials"
    }
  ],
  "schema:instrument": [
    {
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "ARL SEMQ",
      "schema:additionalType": [
        {
          "@id": "ada:EPMAInstrument"
        },
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "schema:manufacturer": {
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "ARL"
      },
      "schema:model": {
        "@type": [
          "schema:ProductModel"
        ],
        "schema:name": "SEMQ"
      },
      "schema:hasPart": [
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "WDS Spectrometer",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "WDS Spectrometer Array",
          "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
          "@id": "ex:concord-glass-v1-0-6/instrument/ada-EPMAInstrument/part/WDS-Spectrometer"
        }
      ],
      "@id": "ex:concord-glass-v1-0-6/instrument/ada-EPMAInstrument"
    },
    {
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:name": "Probe for EPMA",
      "schema:version": "9.6.4",
      "ada:toolRole": "acquisition",
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "Concord University, Athens, West Virginia, USA"
  },
  "schema:agent": {
    "@type": [
      "schema:Organization"
    ],
    "schema:name": "Concord University"
  },
  "ada:methodParameters": [
    {
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:name": "Additional Notes",
      "schema:valueName": "additionalNotes",
      "ada:fieldScope": "method",
      "ada:category": "General",
      "ada:dataType": "string",
      "schema:readonlyValue": true,
      "schema:valueRequired": false,
      "schema:defaultValue": "Water by difference included in x-ray matrix corrections for improved accuracy on hydrated glasses; offline multi-standard blank correction; offline standards-based normalization",
      "ada:tier": "O"
    }
  ],
  "schema:actionProcess": {
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "EPMA WDS tephra glass analytical workflow",
    "schema:step": [
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Sample preparation",
        "schema:position": 1,
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:description": "Tephra glass grains mounted, polished, and carbon coated for EPMA.",
        "schema:result": {
          "@id": "#preparedMount"
        },
        "schema:instrument": [
          {
            "@type": [
              "schema:ChemicalSubstance"
            ],
            "schema:name": "Carbon",
            "ada:reagentRole": "coatingMaterial",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          }
        ]
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Instrument calibration",
        "schema:position": 2,
        "schema:description": "Calibrate WDS spectrometers on primary standards. Verify on secondary standards at start and end of session.",
        "schema:object": {
          "@id": "#preparedMount"
        },
        "schema:instrument": [
          {
            "@type": [
              "schema:ChemicalSubstance"
            ],
            "schema:name": "Albite",
            "ada:reagentRole": "primaryStandard",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:ChemicalSubstance"
            ],
            "schema:name": "Kaersutite amphibole",
            "ada:reagentRole": "primaryStandard",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:DefinedTerm"
            ],
            "schema:name": "Lipari obsidian ID3506",
            "ada:reagentRole": "secondaryStandard",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:DefinedTerm"
            ],
            "schema:name": "USGS BHVO-2g",
            "ada:reagentRole": "secondaryStandard",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:DefinedTerm"
            ],
            "schema:name": "USGS NKT-1g",
            "ada:reagentRole": "secondaryStandard",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          }
        ]
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "WDS data acquisition",
        "schema:position": 3,
        "schema:description": "Quantitative WDS analysis at 15 kV / 6 nA. Si, Al, Na acquired first to minimize beam damage with TDI correction.",
        "schema:additionalProperty": [
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Accelerating Voltage",
            "schema:valueName": "acceleratingVoltage",
            "ada:fieldScope": "method",
            "ada:category": "Beam Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": true,
            "schema:valueRequired": true,
            "schema:defaultValue": 15,
            "schema:unitText": "kV",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Beam Current",
            "schema:valueName": "beamCurrent",
            "ada:fieldScope": "method",
            "ada:category": "Beam Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": true,
            "schema:valueRequired": true,
            "schema:defaultValue": 6,
            "schema:minValue": 1,
            "schema:maxValue": 200,
            "schema:unitText": "nA",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Beam Diameter",
            "schema:valueName": "beamDiameter",
            "ada:fieldScope": "session",
            "ada:category": "Beam Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": 10,
            "schema:minValue": 0,
            "schema:maxValue": 50,
            "schema:unitText": "um",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Beam Damage Minimization",
            "schema:valueName": "beamDamageMinimization",
            "schema:inDefinedTermSet": {
              "@id": "https://vocab.onegeochemistry.org/epma/beam-damage-methods"
            },
            "ada:fieldScope": "method",
            "ada:category": "Beam Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": true,
            "schema:valueRequired": false,
            "schema:defaultValue": "Si, Al, Na acquired first; 6-7 time intervals for TDI correction",
            "ada:tier": "R"
          }
        ],
        "schema:result": {
          "@id": "#rawAnalyses"
        }
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:position": 4,
        "schema:description": "Matrix correction, blank correction, and standards-based normalization using Probe for EPMA.",
        "schema:object": {
          "@id": "#rawAnalyses"
        },
        "schema:additionalProperty": [
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Matrix Correction Model",
            "schema:valueName": "matrixCorrectionModel",
            "schema:propertyID": [
              {
                "@id": "https://vocab.onegeochemistry.org/epma/matrix-correction"
              }
            ],
            "schema:inDefinedTermSet": {
              "@id": "https://vocab.onegeochemistry.org/epma/matrix-correction-models"
            },
            "ada:fieldScope": "method",
            "ada:category": "Data Processing",
            "ada:dataType": "string",
            "schema:readonlyValue": true,
            "schema:valueRequired": true,
            "schema:defaultValue": "Armstrong/Packwood-Brown 1981 MAS Phi(pz) with CITZMU MACs",
            "ada:tier": "M"
          }
        ],
        "schema:result": {
          "@id": "#quantifiedResults"
        },
        "schema:instrument": [
          {
            "@type": [
              "schema:SoftwareApplication"
            ],
            "schema:name": "Probe for EPMA",
            "schema:version": "9.6.4",
            "ada:toolRole": "dataReduction",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q7397"
              }
            ]
          }
        ]
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Quality control",
        "schema:position": 5,
        "schema:description": "Secondary standards analysed at start and end of every session. Drift correction by interpolation of primary standard calibrations.",
        "schema:object": {
          "@id": "#quantifiedResults"
        },
        "schema:additionalProperty": [
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Drift Correction",
            "schema:valueName": "driftCorrection",
            "ada:fieldScope": "session",
            "ada:category": "Quality Control",
            "ada:dataType": "string",
            "schema:readonlyValue": false,
            "schema:valueRequired": false,
            "schema:defaultValue": "Primary reference materials at start/end of session; calibration interpolated",
            "ada:tier": "R"
          }
        ],
        "dqv:hasQualityMeasurement": [
          {
            "@type": [
              "dqv:QualityMeasurement"
            ],
            "dqv:isMeasurementOf": "analytical precision (1-sigma)",
            "dqv:value": "Reported per element on secondary standards; see relatedLink publications"
          }
        ]
      }
    ]
  },
  "ada:targetSpeciesTemplate": {
    "ada:targetSpeciesColumns": [
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Analysed Oxide/Element",
        "schema:valueName": "targetSpecies",
        "schema:description": "Each row in the analyte table identifies the analyzed constituent for that row (e.g. an oxide, element, or isotope). In the long run, values should come from a DefinedTermSet; for now they are strings.",
        "ada:dataType": "string",
        "schema:readonlyValue": true,
        "schema:valueRequired": true,
        "ada:tier": "M",
        "ada:cdifPropertyPath": "#/schema:variableMeasured/schema:name"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Beam Current (nA)",
        "schema:valueName": "beamCurrent",
        "ada:dataType": "number",
        "schema:valueRequired": true,
        "schema:minValue": 1,
        "schema:maxValue": 200,
        "schema:unitText": "nA",
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Spectrometer",
        "schema:valueName": "spectrometer",
        "ada:dataType": "string",
        "schema:valueRequired": false,
        "ada:tier": "R"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Sequence",
        "schema:valueName": "sequence",
        "ada:dataType": "integer",
        "schema:valueRequired": false,
        "ada:tier": "R"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Diffracting Crystal",
        "schema:valueName": "diffractingCrystal",
        "schema:inDefinedTermSet": {
          "@id": "https://vocab.onegeochemistry.org/epma/diffracting-crystals"
        },
        "ada:dataType": "string",
        "schema:valueRequired": true,
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Detector Type",
        "schema:valueName": "detectorType",
        "ada:dataType": "string",
        "schema:valueRequired": false,
        "ada:tier": "R",
        "schema:inDefinedTermSet": {
          "@type": "schema:DefinedTermSet",
          "schema:hasDefinedTerm": [
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "xenon",
              "schema:name": "xenon"
            },
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "P-10",
              "schema:name": "P-10"
            },
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "SDD",
              "schema:name": "SDD"
            },
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "Si(Li)",
              "schema:name": "Si(Li)"
            },
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "Other",
              "schema:name": "Other"
            }
          ],
          "schema:name": "Detector Type vocabulary"
        }
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "X-ray Line",
        "schema:valueName": "xrayLine",
        "schema:inDefinedTermSet": {
          "@id": "https://vocab.onegeochemistry.org/epma/xray-lines"
        },
        "ada:dataType": "string",
        "schema:valueRequired": true,
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Peak Counting Time (s)",
        "schema:valueName": "peakCountingTime",
        "ada:dataType": "number",
        "schema:valueRequired": true,
        "schema:minValue": 1,
        "schema:unitText": "seconds",
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Background Method",
        "schema:valueName": "backgroundMethod",
        "schema:inDefinedTermSet": {
          "@id": "https://vocab.onegeochemistry.org/epma/background-methods"
        },
        "ada:dataType": "string",
        "schema:valueRequired": true,
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Background Counting Time (s)",
        "schema:valueName": "backgroundCountingTime",
        "ada:dataType": "number",
        "schema:valueRequired": true,
        "schema:minValue": 1,
        "schema:unitText": "seconds",
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "WDS PHA Setting",
        "schema:valueName": "phaSettings",
        "ada:dataType": "string",
        "schema:valueRequired": false,
        "ada:tier": "R",
        "schema:inDefinedTermSet": {
          "@type": "schema:DefinedTermSet",
          "schema:hasDefinedTerm": [
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "Integral",
              "schema:name": "Integral"
            },
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "Differential",
              "schema:name": "Differential"
            }
          ],
          "schema:name": "WDS PHA Setting vocabulary"
        }
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Calibration Standard Name",
        "schema:valueName": "calibrationStandardName",
        "ada:dataType": "string",
        "schema:valueRequired": true,
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Normalization Method",
        "schema:valueName": "normalizationMethod",
        "ada:dataType": "string",
        "schema:valueRequired": false,
        "ada:tier": "O"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Normalization Standards",
        "schema:valueName": "normalizationStandards",
        "ada:dataType": "string",
        "schema:valueRequired": false,
        "ada:tier": "O"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Detection Limit",
        "schema:valueName": "detectionLimit",
        "ada:dataType": "number",
        "schema:valueRequired": false,
        "ada:tier": "R"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Detection Limit Unit",
        "schema:valueName": "detectionLimitUnit",
        "ada:dataType": "string",
        "schema:valueRequired": false,
        "ada:tier": "R"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Detection Limit Method",
        "schema:valueName": "detectionLimitMethod",
        "ada:dataType": "string",
        "schema:valueRequired": false,
        "ada:tier": "R"
      }
    ],
    "ada:defaultTargetSpecies": [
      "SiO2",
      "TiO2"
    ]
  }
}
```

#### ttl
```ttl
@prefix ada: <https://ada.astromat.org/metadata/> .
@prefix bios: <https://bioschemas.org/> .
@prefix dqv: <http://www.w3.org/ns/dqv#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix schema1: <http://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://registry.onegeochemistry.org/methods/concord-glass-v1-0-6> a schema1:Action,
        schema1:HowTo,
        prov:Plan,
        ada:TAPPDefinition,
        bios:LabProtocol ;
    schema1:actionProcess [ a schema1:HowTo ;
            schema1:name "EPMA WDS tephra glass analytical workflow" ;
            schema1:step [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalProperty [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue 10 ;
                            schema1:maxValue 50 ;
                            schema1:minValue 0 ;
                            schema1:name "Beam Diameter" ;
                            schema1:readonlyValue false ;
                            schema1:unitText "um" ;
                            schema1:valueName "beamDiameter" ;
                            schema1:valueRequired true ;
                            ada:category "Beam Conditions" ;
                            ada:dataType "number" ;
                            ada:fieldScope "session" ;
                            ada:tier "M" ],
                        [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue 15 ;
                            schema1:name "Accelerating Voltage" ;
                            schema1:readonlyValue true ;
                            schema1:unitText "kV" ;
                            schema1:valueName "acceleratingVoltage" ;
                            schema1:valueRequired true ;
                            ada:category "Beam Conditions" ;
                            ada:dataType "number" ;
                            ada:fieldScope "method" ;
                            ada:tier "M" ],
                        [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue 6 ;
                            schema1:maxValue 200 ;
                            schema1:minValue 1 ;
                            schema1:name "Beam Current" ;
                            schema1:readonlyValue true ;
                            schema1:unitText "nA" ;
                            schema1:valueName "beamCurrent" ;
                            schema1:valueRequired true ;
                            ada:category "Beam Conditions" ;
                            ada:dataType "number" ;
                            ada:fieldScope "method" ;
                            ada:tier "M" ],
                        [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue "Si, Al, Na acquired first; 6-7 time intervals for TDI correction" ;
                            schema1:inDefinedTermSet <https://vocab.onegeochemistry.org/epma/beam-damage-methods> ;
                            schema1:name "Beam Damage Minimization" ;
                            schema1:readonlyValue true ;
                            schema1:valueName "beamDamageMinimization" ;
                            schema1:valueRequired false ;
                            ada:category "Beam Conditions" ;
                            ada:dataType "string" ;
                            ada:fieldScope "method" ;
                            ada:tier "R" ] ;
                    schema1:description "Quantitative WDS analysis at 15 kV / 6 nA. Si, Al, Na acquired first to minimize beam damage with TDI correction." ;
                    schema1:name "WDS data acquisition" ;
                    schema1:position 3 ;
                    schema1:result <file:///github/workspace/#rawAnalyses> ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalProperty [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue "Armstrong/Packwood-Brown 1981 MAS Phi(pz) with CITZMU MACs" ;
                            schema1:inDefinedTermSet <https://vocab.onegeochemistry.org/epma/matrix-correction-models> ;
                            schema1:name "Matrix Correction Model" ;
                            schema1:propertyID <https://vocab.onegeochemistry.org/epma/matrix-correction> ;
                            schema1:readonlyValue true ;
                            schema1:valueName "matrixCorrectionModel" ;
                            schema1:valueRequired true ;
                            ada:category "Data Processing" ;
                            ada:dataType "string" ;
                            ada:fieldScope "method" ;
                            ada:tier "M" ] ;
                    schema1:description "Matrix correction, blank correction, and standards-based normalization using Probe for EPMA." ;
                    schema1:instrument [ a schema1:SoftwareApplication ;
                            schema1:additionalType <https://www.wikidata.org/entity/Q7397> ;
                            schema1:name "Probe for EPMA" ;
                            schema1:version "9.6.4" ;
                            ada:toolRole "dataReduction" ] ;
                    schema1:name "Data processing" ;
                    schema1:object <file:///github/workspace/#rawAnalyses> ;
                    schema1:position 4 ;
                    schema1:result <file:///github/workspace/#quantifiedResults> ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalProperty [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue "Primary reference materials at start/end of session; calibration interpolated" ;
                            schema1:name "Drift Correction" ;
                            schema1:readonlyValue false ;
                            schema1:valueName "driftCorrection" ;
                            schema1:valueRequired false ;
                            ada:category "Quality Control" ;
                            ada:dataType "string" ;
                            ada:fieldScope "session" ;
                            ada:tier "R" ] ;
                    schema1:description "Secondary standards analysed at start and end of every session. Drift correction by interpolation of primary standard calibrations." ;
                    schema1:name "Quality control" ;
                    schema1:object <file:///github/workspace/#quantifiedResults> ;
                    schema1:position 5 ;
                    dqv:hasQualityMeasurement [ a dqv:QualityMeasurement ;
                            dqv:isMeasurementOf "analytical precision (1-sigma)" ;
                            dqv:value "Reported per element on secondary standards; see relatedLink publications" ] ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "Tephra glass grains mounted, polished, and carbon coated for EPMA." ;
                    schema1:instrument [ a schema1:ChemicalSubstance ;
                            schema1:additionalType <https://www.wikidata.org/entity/Q2356542> ;
                            schema1:name "Carbon" ;
                            ada:reagentRole "coatingMaterial" ] ;
                    schema1:name "Sample preparation" ;
                    schema1:position 1 ;
                    schema1:result <file:///github/workspace/#preparedMount> ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:description "Calibrate WDS spectrometers on primary standards. Verify on secondary standards at start and end of session." ;
                    schema1:instrument [ a schema1:ChemicalSubstance ;
                            schema1:additionalType <https://www.wikidata.org/entity/Q2356542> ;
                            schema1:name "Albite" ;
                            ada:reagentRole "primaryStandard" ],
                        [ a schema1:ChemicalSubstance ;
                            schema1:additionalType <https://www.wikidata.org/entity/Q2356542> ;
                            schema1:name "Kaersutite amphibole" ;
                            ada:reagentRole "primaryStandard" ],
                        [ a schema1:DefinedTerm ;
                            schema1:additionalType <https://www.wikidata.org/entity/Q2356542> ;
                            schema1:name "Lipari obsidian ID3506" ;
                            ada:reagentRole "secondaryStandard" ],
                        [ a schema1:DefinedTerm ;
                            schema1:additionalType <https://www.wikidata.org/entity/Q2356542> ;
                            schema1:name "USGS BHVO-2g" ;
                            ada:reagentRole "secondaryStandard" ],
                        [ a schema1:DefinedTerm ;
                            schema1:additionalType <https://www.wikidata.org/entity/Q2356542> ;
                            schema1:name "USGS NKT-1g" ;
                            ada:reagentRole "secondaryStandard" ] ;
                    schema1:name "Instrument calibration" ;
                    schema1:object <file:///github/workspace/#preparedMount> ;
                    schema1:position 2 ] ] ;
    schema1:agent [ a schema1:Organization ;
            schema1:name "Concord University" ] ;
    schema1:datePublished "2011-10-20" ;
    schema1:instrument [ a schema1:SoftwareApplication ;
            schema1:additionalType <https://www.wikidata.org/entity/Q7397> ;
            schema1:name "Probe for EPMA" ;
            schema1:version "9.6.4" ;
            ada:toolRole "acquisition" ],
        <https://example.org/concord-glass-v1-0-6/instrument/ada-EPMAInstrument> ;
    schema1:location [ a schema1:Place ;
            schema1:name "Concord University, Athens, West Virginia, USA" ] ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:inDefinedTermSet "https://vocab.onegeochemistry.org/techniques" ;
            schema1:name "EPMA-WDS" ] ;
    schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
    schema1:object [ a schema1:DefinedTerm ;
            schema1:inDefinedTermSet "https://vocab.onegeochemistry.org/materials" ;
            schema1:name "silicate glass" ] ;
    schema1:version "1.0.6" ;
    ada:methodParameters [ a schema1:PropertyValueSpecification ;
            schema1:defaultValue "Water by difference included in x-ray matrix corrections for improved accuracy on hydrated glasses; offline multi-standard blank correction; offline standards-based normalization" ;
            schema1:name "Additional Notes" ;
            schema1:readonlyValue true ;
            schema1:valueName "additionalNotes" ;
            schema1:valueRequired false ;
            ada:category "General" ;
            ada:dataType "string" ;
            ada:fieldScope "method" ;
            ada:tier "O" ] ;
    ada:targetSpeciesTemplate [ ada:defaultTargetSpecies "SiO2",
                "TiO2" ;
            ada:targetSpeciesColumns [ a schema1:PropertyValueSpecification ;
                    schema1:description "Each row in the analyte table identifies the analyzed constituent for that row (e.g. an oxide, element, or isotope). In the long run, values should come from a DefinedTermSet; for now they are strings." ;
                    schema1:name "Analysed Oxide/Element" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "targetSpecies" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:inDefinedTermSet <https://vocab.onegeochemistry.org/epma/background-methods> ;
                    schema1:name "Background Method" ;
                    schema1:valueName "backgroundMethod" ;
                    schema1:valueRequired true ;
                    ada:dataType "string" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:inDefinedTermSet <https://vocab.onegeochemistry.org/epma/diffracting-crystals> ;
                    schema1:name "Diffracting Crystal" ;
                    schema1:valueName "diffractingCrystal" ;
                    schema1:valueRequired true ;
                    ada:dataType "string" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:inDefinedTermSet <https://vocab.onegeochemistry.org/epma/xray-lines> ;
                    schema1:name "X-ray Line" ;
                    schema1:valueName "xrayLine" ;
                    schema1:valueRequired true ;
                    ada:dataType "string" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:inDefinedTermSet [ a schema1:DefinedTermSet ;
                            schema1:hasDefinedTerm [ a schema1:DefinedTerm ;
                                    schema1:name "Other" ;
                                    schema1:termCode "Other" ],
                                [ a schema1:DefinedTerm ;
                                    schema1:name "P-10" ;
                                    schema1:termCode "P-10" ],
                                [ a schema1:DefinedTerm ;
                                    schema1:name "SDD" ;
                                    schema1:termCode "SDD" ],
                                [ a schema1:DefinedTerm ;
                                    schema1:name "Si(Li)" ;
                                    schema1:termCode "Si(Li)" ],
                                [ a schema1:DefinedTerm ;
                                    schema1:name "xenon" ;
                                    schema1:termCode "xenon" ] ;
                            schema1:name "Detector Type vocabulary" ] ;
                    schema1:name "Detector Type" ;
                    schema1:valueName "detectorType" ;
                    schema1:valueRequired false ;
                    ada:dataType "string" ;
                    ada:tier "R" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:inDefinedTermSet [ a schema1:DefinedTermSet ;
                            schema1:hasDefinedTerm [ a schema1:DefinedTerm ;
                                    schema1:name "Differential" ;
                                    schema1:termCode "Differential" ],
                                [ a schema1:DefinedTerm ;
                                    schema1:name "Integral" ;
                                    schema1:termCode "Integral" ] ;
                            schema1:name "WDS PHA Setting vocabulary" ] ;
                    schema1:name "WDS PHA Setting" ;
                    schema1:valueName "phaSettings" ;
                    schema1:valueRequired false ;
                    ada:dataType "string" ;
                    ada:tier "R" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:maxValue 200 ;
                    schema1:minValue 1 ;
                    schema1:name "Beam Current (nA)" ;
                    schema1:unitText "nA" ;
                    schema1:valueName "beamCurrent" ;
                    schema1:valueRequired true ;
                    ada:dataType "number" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:minValue 1 ;
                    schema1:name "Background Counting Time (s)" ;
                    schema1:unitText "seconds" ;
                    schema1:valueName "backgroundCountingTime" ;
                    schema1:valueRequired true ;
                    ada:dataType "number" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:minValue 1 ;
                    schema1:name "Peak Counting Time (s)" ;
                    schema1:unitText "seconds" ;
                    schema1:valueName "peakCountingTime" ;
                    schema1:valueRequired true ;
                    ada:dataType "number" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:name "Calibration Standard Name" ;
                    schema1:valueName "calibrationStandardName" ;
                    schema1:valueRequired true ;
                    ada:dataType "string" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:name "Detection Limit Method" ;
                    schema1:valueName "detectionLimitMethod" ;
                    schema1:valueRequired false ;
                    ada:dataType "string" ;
                    ada:tier "R" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:name "Detection Limit Unit" ;
                    schema1:valueName "detectionLimitUnit" ;
                    schema1:valueRequired false ;
                    ada:dataType "string" ;
                    ada:tier "R" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:name "Detection Limit" ;
                    schema1:valueName "detectionLimit" ;
                    schema1:valueRequired false ;
                    ada:dataType "number" ;
                    ada:tier "R" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:name "Normalization Method" ;
                    schema1:valueName "normalizationMethod" ;
                    schema1:valueRequired false ;
                    ada:dataType "string" ;
                    ada:tier "O" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:name "Normalization Standards" ;
                    schema1:valueName "normalizationStandards" ;
                    schema1:valueRequired false ;
                    ada:dataType "string" ;
                    ada:tier "O" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:name "Sequence" ;
                    schema1:valueName "sequence" ;
                    schema1:valueRequired false ;
                    ada:dataType "integer" ;
                    ada:tier "R" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:name "Spectrometer" ;
                    schema1:valueName "spectrometer" ;
                    schema1:valueRequired false ;
                    ada:dataType "string" ;
                    ada:tier "R" ] ] .

<https://example.org/concord-glass-v1-0-6/instrument/ada-EPMAInstrument> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType ada:EPMAInstrument,
        <https://www.wikidata.org/entity/Q3099911> ;
    schema1:hasPart <https://example.org/concord-glass-v1-0-6/instrument/ada-EPMAInstrument/part/WDS-Spectrometer> ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "ARL" ] ;
    schema1:model [ a schema1:ProductModel ;
            schema1:name "SEMQ" ] ;
    schema1:name "ARL SEMQ" .

<https://example.org/concord-glass-v1-0-6/instrument/ada-EPMAInstrument/part/WDS-Spectrometer> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "WDS Spectrometer" ;
    schema1:description "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows" ;
    schema1:name "WDS Spectrometer Array" .


```


### NMNH Spinel Oxybarometry TAPP Definition (NMNH Smithsonian)
Spinel oxybarometry TAPP definition at NMNH Smithsonian, modeled as
a prov:Plan + schema:Action + schema:HowTo. Workflow with 5 steps including
calibration with Smithsonian reference standards carrying
catalog identifiers and citations. Multiple target materials
(spinel, olivine, orthopyroxene) via schema:object.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "ada": "https://ada.astromat.org/metadata/",
    "ex": "https://example.org/",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "bios": "https://bioschemas.org/",
    "dqv": "http://www.w3.org/ns/dqv#",
    "prov": "http://www.w3.org/ns/prov#",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "nxs": "https://manual.nexusformat.org/classes/"
  },
  "@id": "https://registry.onegeochemistry.org/methods/nmnh-spinel-oxybar-v1",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "Spinel oxybarometry version 1",
  "schema:version": "1.0",
  "schema:datePublished": "2013-11-08",
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "EPMA-WDS",
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques"
    }
  ],
  "schema:object": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "spinel",
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/materials"
    },
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "olivine",
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/materials"
    },
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "orthopyroxene",
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/materials"
    }
  ],
  "schema:instrument": [
    {
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "JEOL JXA-8900 Superprobe; JEOL JXA-8530F Hyperprobe",
      "schema:manufacturer": {
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "JEOL"
      },
      "schema:model": {
        "@type": [
          "schema:ProductModel"
        ],
        "schema:name": "JXA-8900"
      },
      "schema:hasPart": [
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "WDS Spectrometer",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "WDS Spectrometer Array",
          "schema:description": "5 WDS spectrometers with TAPx2, LiFx2, PETJ, LiFH.",
          "@id": "ex:nmnh-spinel-oxybar-v1/instrument/instrument/part/WDS-Spectrometer"
        }
      ],
      "schema:additionalType": [
        {
          "@id": "nxs:base_classes/NXinstrument.html"
        },
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "@id": "ex:nmnh-spinel-oxybar-v1/instrument/instrument"
    },
    {
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:name": "Probe for EPMA",
      "ada:toolRole": "acquisition",
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "National Museum of Natural History, Smithsonian Institution"
  },
  "schema:agent": {
    "@type": [
      "schema:Organization"
    ],
    "schema:name": "Smithsonian Institution, Department of Mineral Sciences"
  },
  "ada:methodParameters": [
    {
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:name": "WDS Utilization",
      "schema:valueName": "wdsUtilization",
      "ada:fieldScope": "method",
      "ada:category": "Instrument & Software",
      "ada:dataType": "string",
      "schema:readonlyValue": true,
      "schema:valueRequired": true,
      "schema:defaultValue": "Yes",
      "ada:tier": "M",
      "schema:inDefinedTermSet": {
        "@type": "schema:DefinedTermSet",
        "schema:hasDefinedTerm": [
          {
            "@type": "schema:DefinedTerm",
            "schema:termCode": "Yes",
            "schema:name": "Yes"
          },
          {
            "@type": "schema:DefinedTerm",
            "schema:termCode": "No",
            "schema:name": "No"
          }
        ],
        "schema:name": "WDS Utilization vocabulary"
      }
    },
    {
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:name": "EDS Utilization",
      "schema:valueName": "edsUtilization",
      "ada:fieldScope": "method",
      "ada:category": "Instrument & Software",
      "ada:dataType": "string",
      "schema:readonlyValue": true,
      "schema:valueRequired": true,
      "schema:defaultValue": "No",
      "ada:tier": "M",
      "schema:inDefinedTermSet": {
        "@type": "schema:DefinedTermSet",
        "schema:hasDefinedTerm": [
          {
            "@type": "schema:DefinedTerm",
            "schema:termCode": "Yes",
            "schema:name": "Yes"
          },
          {
            "@type": "schema:DefinedTerm",
            "schema:termCode": "No",
            "schema:name": "No"
          }
        ],
        "schema:name": "EDS Utilization vocabulary"
      }
    }
  ],
  "schema:actionProcess": {
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "EPMA WDS spinel oxybarometry workflow",
    "schema:step": [
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Sample preparation",
        "schema:position": 1,
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:description": "Spinel-bearing peridotite samples mounted in epoxy, polished, and carbon coated.",
        "schema:result": {
          "@id": "#preparedMount"
        }
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Instrument calibration",
        "schema:position": 2,
        "schema:description": "Calibrate WDS spectrometers on primary Smithsonian standards. Verify with secondary spinel standards from Wood & Virgo (1989), Bryndzia & Wood (1990), and Ionov & Wood (1992).",
        "schema:object": {
          "@id": "#preparedMount"
        },
        "schema:instrument": [
          {
            "@type": [
              "schema:Product"
            ],
            "schema:name": "San Carlos olivine",
            "schema:identifier": {
              "@type": [
                "schema:PropertyValue"
              ],
              "schema:propertyID": "Smithsonian catalog",
              "schema:value": "NMNH 111312/444"
            },
            "ada:reagentRole": "primaryStandard",
            "schema:citation": "Jarosewich et al. (1980), Geostandards Newsletter, 4(1): 43â€“47.",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:Product"
            ],
            "schema:name": "Tiebaghi Mine chromite",
            "schema:identifier": {
              "@type": [
                "schema:PropertyValue"
              ],
              "schema:propertyID": "Smithsonian catalog",
              "schema:value": "NMNH 117075"
            },
            "ada:reagentRole": "primaryStandard",
            "schema:citation": "Jarosewich et al. (1980), Geostandards Newsletter, 4(1): 43â€“47.",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:Product"
            ],
            "schema:name": "Kakanui Hornblende",
            "schema:identifier": {
              "@type": [
                "schema:PropertyValue"
              ],
              "schema:propertyID": "Smithsonian catalog",
              "schema:value": "NMNH 143965"
            },
            "ada:reagentRole": "primaryStandard",
            "schema:citation": "Jarosewich et al. (1980), Geostandards Newsletter, 4(1): 43â€“47.",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:Product"
            ],
            "schema:name": "Spinel",
            "schema:identifier": {
              "@type": [
                "schema:PropertyValue"
              ],
              "schema:propertyID": "Smithsonian catalog",
              "schema:value": "NMNH 136041"
            },
            "ada:reagentRole": "primaryStandard",
            "schema:citation": "Davis et al. (2017), American Mineralogist.",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:Product"
            ],
            "schema:name": "Manganite",
            "schema:identifier": {
              "@type": [
                "schema:PropertyValue"
              ],
              "schema:propertyID": "Smithsonian catalog",
              "schema:value": "NMNH 114887"
            },
            "ada:reagentRole": "primaryStandard",
            "schema:citation": "Davis et al. (2017), American Mineralogist.",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:ChemicalSubstance"
            ],
            "schema:name": "Wollastonite (synthetic, F.R. Boyd)",
            "ada:reagentRole": "primaryStandard",
            "schema:citation": "Davis et al. (2017), American Mineralogist.",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:Product"
            ],
            "schema:name": "IO-5657, PS-216, Vi314-5, IM8703, DB8803-3, BAR8601-10, MO4334-14, KLB8320",
            "schema:description": "Secondary spinel standards for Fe3+/Î£Fe calibration",
            "ada:reagentRole": "secondaryStandard",
            "schema:citation": "Wood & Virgo (1989); Bryndzia & Wood (1990); Ionov & Wood (1992).",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          }
        ]
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "WDS data acquisition",
        "schema:position": 3,
        "schema:description": "Quantitative WDS analysis at 15 kV / 40 nA, focused beam. 5 spectrometers measuring SiO2, TiO2, Al2O3, Cr2O3, FeOT, MnO, MgO, CaO, NiO simultaneously.",
        "schema:additionalProperty": [
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Accelerating Voltage",
            "schema:valueName": "acceleratingVoltage",
            "ada:fieldScope": "method",
            "ada:category": "Beam Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": true,
            "schema:valueRequired": true,
            "schema:defaultValue": 15,
            "schema:unitText": "kV",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Beam Current",
            "schema:valueName": "beamCurrent",
            "ada:fieldScope": "method",
            "ada:category": "Beam Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": true,
            "schema:valueRequired": true,
            "schema:defaultValue": 40,
            "schema:minValue": 1,
            "schema:maxValue": 200,
            "schema:unitText": "nA",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Beam Diameter",
            "schema:valueName": "beamDiameter",
            "schema:inDefinedTermSet": {
              "@id": "https://vocab.onegeochemistry.org/epma/beam-modes"
            },
            "ada:fieldScope": "method",
            "ada:category": "Beam Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": true,
            "schema:valueRequired": true,
            "schema:defaultValue": "Focused beam",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Beam Raster",
            "schema:valueName": "beamRaster",
            "ada:fieldScope": "method",
            "ada:category": "Beam Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": true,
            "schema:valueRequired": false,
            "schema:defaultValue": "none",
            "ada:tier": "R"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Beam Damage Minimization",
            "schema:valueName": "beamDamageMinimization",
            "ada:fieldScope": "method",
            "ada:category": "Beam Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": true,
            "schema:valueRequired": false,
            "schema:defaultValue": "not applicable",
            "ada:tier": "R"
          }
        ],
        "schema:result": {
          "@id": "#rawAnalyses"
        }
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:position": 4,
        "schema:description": "Matrix correction using CITZAF. Fe3+/Î£Fe calculated from spinel stoichiometry using flank method calibrated against secondary spinel standards with known MÃ¶ssbauer Fe3+/Î£Fe ratios.",
        "schema:object": {
          "@id": "#rawAnalyses"
        },
        "schema:additionalProperty": [
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Matrix Correction Model",
            "schema:valueName": "matrixCorrectionModel",
            "schema:propertyID": [
              {
                "@id": "https://vocab.onegeochemistry.org/epma/matrix-correction"
              }
            ],
            "schema:inDefinedTermSet": {
              "@id": "https://vocab.onegeochemistry.org/epma/matrix-correction-models"
            },
            "ada:fieldScope": "method",
            "ada:category": "Data Processing",
            "ada:dataType": "string",
            "schema:readonlyValue": true,
            "schema:valueRequired": true,
            "schema:defaultValue": "CITZAF",
            "ada:tier": "M"
          }
        ],
        "schema:result": {
          "@id": "#quantifiedResults"
        },
        "schema:instrument": [
          {
            "@type": [
              "schema:SoftwareApplication"
            ],
            "schema:name": "Probe for EPMA",
            "ada:toolRole": "dataReduction",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q7397"
              }
            ]
          }
        ]
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Quality control",
        "schema:position": 5,
        "schema:description": "Primary and secondary standards run at start and end of session; subset run regularly during session.",
        "schema:object": {
          "@id": "#quantifiedResults"
        },
        "schema:additionalProperty": [
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Drift Correction",
            "schema:valueName": "driftCorrection",
            "ada:fieldScope": "session",
            "ada:category": "Quality Control",
            "ada:dataType": "string",
            "schema:readonlyValue": false,
            "schema:valueRequired": false,
            "schema:defaultValue": "Primary and secondary standards at start/end; subset run regularly during session.",
            "ada:tier": "R"
          }
        ],
        "dqv:hasQualityMeasurement": [
          {
            "@type": [
              "dqv:QualityMeasurement"
            ],
            "dqv:isMeasurementOf": "analytical reproducibility",
            "dqv:value": "Davis et al. (2017) report reproducibility on spinels PS211, PS212, OC231350, KLB8304"
          }
        ]
      }
    ]
  },
  "ada:targetSpeciesTemplate": {
    "ada:targetSpeciesColumns": [
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Analysed Oxide/Element",
        "schema:valueName": "targetSpecies",
        "schema:description": "Each row in the analyte table identifies the analyzed constituent for that row (e.g. an oxide, element, or isotope). In the long run, values should come from a DefinedTermSet; for now they are strings.",
        "ada:dataType": "string",
        "schema:readonlyValue": true,
        "schema:valueRequired": true,
        "ada:tier": "M",
        "ada:cdifPropertyPath": "#/schema:variableMeasured/schema:name"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Beam Current (nA)",
        "schema:valueName": "beamCurrent",
        "ada:dataType": "number",
        "schema:valueRequired": true,
        "schema:minValue": 1,
        "schema:maxValue": 200,
        "schema:unitText": "nA",
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Spectrometer",
        "schema:valueName": "spectrometer",
        "ada:dataType": "string",
        "schema:valueRequired": false,
        "ada:tier": "R"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Diffracting Crystal",
        "schema:valueName": "diffractingCrystal",
        "schema:inDefinedTermSet": {
          "@id": "https://vocab.onegeochemistry.org/epma/diffracting-crystals"
        },
        "ada:dataType": "string",
        "schema:valueRequired": true,
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "X-ray Line",
        "schema:valueName": "xrayLine",
        "schema:inDefinedTermSet": {
          "@id": "https://vocab.onegeochemistry.org/epma/xray-lines"
        },
        "ada:dataType": "string",
        "schema:valueRequired": true,
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Peak Counting Time (s)",
        "schema:valueName": "peakCountingTime",
        "ada:dataType": "number",
        "schema:valueRequired": true,
        "schema:minValue": 1,
        "schema:unitText": "seconds",
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Background Method",
        "schema:valueName": "backgroundMethod",
        "schema:inDefinedTermSet": {
          "@id": "https://vocab.onegeochemistry.org/epma/background-methods"
        },
        "ada:dataType": "string",
        "schema:valueRequired": true,
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Background Counting Time (s)",
        "schema:valueName": "backgroundCountingTime",
        "ada:dataType": "number",
        "schema:valueRequired": true,
        "schema:minValue": 1,
        "schema:unitText": "seconds",
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Calibration Standard Name",
        "schema:valueName": "calibrationStandardName",
        "ada:dataType": "string",
        "schema:valueRequired": true,
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Calibration Standard ID",
        "schema:valueName": "calibrationStandardID",
        "ada:dataType": "string",
        "schema:valueRequired": false,
        "ada:tier": "R"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Citation for Standard",
        "schema:valueName": "citationForStandard",
        "ada:dataType": "string",
        "schema:valueRequired": false,
        "ada:tier": "R"
      }
    ],
    "ada:defaultTargetSpecies": [
      "SiO2",
      "TiO2",
      "Al2O3",
      "Cr2O3",
      "FeOT",
      "MnO",
      "MgO",
      "CaO",
      "NiO"
    ]
  },
  "schema:relatedLink": []
}

```

#### jsonld
```jsonld
{
  "@context": [
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/tappDefinition/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ada": "https://ada.astromat.org/metadata/",
      "ex": "https://example.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "dqv": "http://www.w3.org/ns/dqv#",
      "prov": "http://www.w3.org/ns/prov#",
      "skos": "http://www.w3.org/2004/02/skos/core#",
      "nxs": "https://manual.nexusformat.org/classes/"
    }
  ],
  "@id": "https://registry.onegeochemistry.org/methods/nmnh-spinel-oxybar-v1",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "Spinel oxybarometry version 1",
  "schema:version": "1.0",
  "schema:datePublished": "2013-11-08",
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "EPMA-WDS",
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques"
    }
  ],
  "schema:object": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "spinel",
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/materials"
    },
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "olivine",
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/materials"
    },
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "orthopyroxene",
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/materials"
    }
  ],
  "schema:instrument": [
    {
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "JEOL JXA-8900 Superprobe; JEOL JXA-8530F Hyperprobe",
      "schema:manufacturer": {
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "JEOL"
      },
      "schema:model": {
        "@type": [
          "schema:ProductModel"
        ],
        "schema:name": "JXA-8900"
      },
      "schema:hasPart": [
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "WDS Spectrometer",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "WDS Spectrometer Array",
          "schema:description": "5 WDS spectrometers with TAPx2, LiFx2, PETJ, LiFH.",
          "@id": "ex:nmnh-spinel-oxybar-v1/instrument/instrument/part/WDS-Spectrometer"
        }
      ],
      "schema:additionalType": [
        {
          "@id": "nxs:base_classes/NXinstrument.html"
        },
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "@id": "ex:nmnh-spinel-oxybar-v1/instrument/instrument"
    },
    {
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:name": "Probe for EPMA",
      "ada:toolRole": "acquisition",
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "National Museum of Natural History, Smithsonian Institution"
  },
  "schema:agent": {
    "@type": [
      "schema:Organization"
    ],
    "schema:name": "Smithsonian Institution, Department of Mineral Sciences"
  },
  "ada:methodParameters": [
    {
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:name": "WDS Utilization",
      "schema:valueName": "wdsUtilization",
      "ada:fieldScope": "method",
      "ada:category": "Instrument & Software",
      "ada:dataType": "string",
      "schema:readonlyValue": true,
      "schema:valueRequired": true,
      "schema:defaultValue": "Yes",
      "ada:tier": "M",
      "schema:inDefinedTermSet": {
        "@type": "schema:DefinedTermSet",
        "schema:hasDefinedTerm": [
          {
            "@type": "schema:DefinedTerm",
            "schema:termCode": "Yes",
            "schema:name": "Yes"
          },
          {
            "@type": "schema:DefinedTerm",
            "schema:termCode": "No",
            "schema:name": "No"
          }
        ],
        "schema:name": "WDS Utilization vocabulary"
      }
    },
    {
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:name": "EDS Utilization",
      "schema:valueName": "edsUtilization",
      "ada:fieldScope": "method",
      "ada:category": "Instrument & Software",
      "ada:dataType": "string",
      "schema:readonlyValue": true,
      "schema:valueRequired": true,
      "schema:defaultValue": "No",
      "ada:tier": "M",
      "schema:inDefinedTermSet": {
        "@type": "schema:DefinedTermSet",
        "schema:hasDefinedTerm": [
          {
            "@type": "schema:DefinedTerm",
            "schema:termCode": "Yes",
            "schema:name": "Yes"
          },
          {
            "@type": "schema:DefinedTerm",
            "schema:termCode": "No",
            "schema:name": "No"
          }
        ],
        "schema:name": "EDS Utilization vocabulary"
      }
    }
  ],
  "schema:actionProcess": {
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "EPMA WDS spinel oxybarometry workflow",
    "schema:step": [
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Sample preparation",
        "schema:position": 1,
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:description": "Spinel-bearing peridotite samples mounted in epoxy, polished, and carbon coated.",
        "schema:result": {
          "@id": "#preparedMount"
        }
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Instrument calibration",
        "schema:position": 2,
        "schema:description": "Calibrate WDS spectrometers on primary Smithsonian standards. Verify with secondary spinel standards from Wood & Virgo (1989), Bryndzia & Wood (1990), and Ionov & Wood (1992).",
        "schema:object": {
          "@id": "#preparedMount"
        },
        "schema:instrument": [
          {
            "@type": [
              "schema:Product"
            ],
            "schema:name": "San Carlos olivine",
            "schema:identifier": {
              "@type": [
                "schema:PropertyValue"
              ],
              "schema:propertyID": "Smithsonian catalog",
              "schema:value": "NMNH 111312/444"
            },
            "ada:reagentRole": "primaryStandard",
            "schema:citation": "Jarosewich et al. (1980), Geostandards Newsletter, 4(1): 43\u00e2\u20ac\u201c47.",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:Product"
            ],
            "schema:name": "Tiebaghi Mine chromite",
            "schema:identifier": {
              "@type": [
                "schema:PropertyValue"
              ],
              "schema:propertyID": "Smithsonian catalog",
              "schema:value": "NMNH 117075"
            },
            "ada:reagentRole": "primaryStandard",
            "schema:citation": "Jarosewich et al. (1980), Geostandards Newsletter, 4(1): 43\u00e2\u20ac\u201c47.",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:Product"
            ],
            "schema:name": "Kakanui Hornblende",
            "schema:identifier": {
              "@type": [
                "schema:PropertyValue"
              ],
              "schema:propertyID": "Smithsonian catalog",
              "schema:value": "NMNH 143965"
            },
            "ada:reagentRole": "primaryStandard",
            "schema:citation": "Jarosewich et al. (1980), Geostandards Newsletter, 4(1): 43\u00e2\u20ac\u201c47.",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:Product"
            ],
            "schema:name": "Spinel",
            "schema:identifier": {
              "@type": [
                "schema:PropertyValue"
              ],
              "schema:propertyID": "Smithsonian catalog",
              "schema:value": "NMNH 136041"
            },
            "ada:reagentRole": "primaryStandard",
            "schema:citation": "Davis et al. (2017), American Mineralogist.",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:Product"
            ],
            "schema:name": "Manganite",
            "schema:identifier": {
              "@type": [
                "schema:PropertyValue"
              ],
              "schema:propertyID": "Smithsonian catalog",
              "schema:value": "NMNH 114887"
            },
            "ada:reagentRole": "primaryStandard",
            "schema:citation": "Davis et al. (2017), American Mineralogist.",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:ChemicalSubstance"
            ],
            "schema:name": "Wollastonite (synthetic, F.R. Boyd)",
            "ada:reagentRole": "primaryStandard",
            "schema:citation": "Davis et al. (2017), American Mineralogist.",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:Product"
            ],
            "schema:name": "IO-5657, PS-216, Vi314-5, IM8703, DB8803-3, BAR8601-10, MO4334-14, KLB8320",
            "schema:description": "Secondary spinel standards for Fe3+/\u00ce\u00a3Fe calibration",
            "ada:reagentRole": "secondaryStandard",
            "schema:citation": "Wood & Virgo (1989); Bryndzia & Wood (1990); Ionov & Wood (1992).",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          }
        ]
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "WDS data acquisition",
        "schema:position": 3,
        "schema:description": "Quantitative WDS analysis at 15 kV / 40 nA, focused beam. 5 spectrometers measuring SiO2, TiO2, Al2O3, Cr2O3, FeOT, MnO, MgO, CaO, NiO simultaneously.",
        "schema:additionalProperty": [
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Accelerating Voltage",
            "schema:valueName": "acceleratingVoltage",
            "ada:fieldScope": "method",
            "ada:category": "Beam Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": true,
            "schema:valueRequired": true,
            "schema:defaultValue": 15,
            "schema:unitText": "kV",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Beam Current",
            "schema:valueName": "beamCurrent",
            "ada:fieldScope": "method",
            "ada:category": "Beam Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": true,
            "schema:valueRequired": true,
            "schema:defaultValue": 40,
            "schema:minValue": 1,
            "schema:maxValue": 200,
            "schema:unitText": "nA",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Beam Diameter",
            "schema:valueName": "beamDiameter",
            "schema:inDefinedTermSet": {
              "@id": "https://vocab.onegeochemistry.org/epma/beam-modes"
            },
            "ada:fieldScope": "method",
            "ada:category": "Beam Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": true,
            "schema:valueRequired": true,
            "schema:defaultValue": "Focused beam",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Beam Raster",
            "schema:valueName": "beamRaster",
            "ada:fieldScope": "method",
            "ada:category": "Beam Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": true,
            "schema:valueRequired": false,
            "schema:defaultValue": "none",
            "ada:tier": "R"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Beam Damage Minimization",
            "schema:valueName": "beamDamageMinimization",
            "ada:fieldScope": "method",
            "ada:category": "Beam Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": true,
            "schema:valueRequired": false,
            "schema:defaultValue": "not applicable",
            "ada:tier": "R"
          }
        ],
        "schema:result": {
          "@id": "#rawAnalyses"
        }
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:position": 4,
        "schema:description": "Matrix correction using CITZAF. Fe3+/\u00ce\u00a3Fe calculated from spinel stoichiometry using flank method calibrated against secondary spinel standards with known M\u00c3\u00b6ssbauer Fe3+/\u00ce\u00a3Fe ratios.",
        "schema:object": {
          "@id": "#rawAnalyses"
        },
        "schema:additionalProperty": [
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Matrix Correction Model",
            "schema:valueName": "matrixCorrectionModel",
            "schema:propertyID": [
              {
                "@id": "https://vocab.onegeochemistry.org/epma/matrix-correction"
              }
            ],
            "schema:inDefinedTermSet": {
              "@id": "https://vocab.onegeochemistry.org/epma/matrix-correction-models"
            },
            "ada:fieldScope": "method",
            "ada:category": "Data Processing",
            "ada:dataType": "string",
            "schema:readonlyValue": true,
            "schema:valueRequired": true,
            "schema:defaultValue": "CITZAF",
            "ada:tier": "M"
          }
        ],
        "schema:result": {
          "@id": "#quantifiedResults"
        },
        "schema:instrument": [
          {
            "@type": [
              "schema:SoftwareApplication"
            ],
            "schema:name": "Probe for EPMA",
            "ada:toolRole": "dataReduction",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q7397"
              }
            ]
          }
        ]
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Quality control",
        "schema:position": 5,
        "schema:description": "Primary and secondary standards run at start and end of session; subset run regularly during session.",
        "schema:object": {
          "@id": "#quantifiedResults"
        },
        "schema:additionalProperty": [
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Drift Correction",
            "schema:valueName": "driftCorrection",
            "ada:fieldScope": "session",
            "ada:category": "Quality Control",
            "ada:dataType": "string",
            "schema:readonlyValue": false,
            "schema:valueRequired": false,
            "schema:defaultValue": "Primary and secondary standards at start/end; subset run regularly during session.",
            "ada:tier": "R"
          }
        ],
        "dqv:hasQualityMeasurement": [
          {
            "@type": [
              "dqv:QualityMeasurement"
            ],
            "dqv:isMeasurementOf": "analytical reproducibility",
            "dqv:value": "Davis et al. (2017) report reproducibility on spinels PS211, PS212, OC231350, KLB8304"
          }
        ]
      }
    ]
  },
  "ada:targetSpeciesTemplate": {
    "ada:targetSpeciesColumns": [
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Analysed Oxide/Element",
        "schema:valueName": "targetSpecies",
        "schema:description": "Each row in the analyte table identifies the analyzed constituent for that row (e.g. an oxide, element, or isotope). In the long run, values should come from a DefinedTermSet; for now they are strings.",
        "ada:dataType": "string",
        "schema:readonlyValue": true,
        "schema:valueRequired": true,
        "ada:tier": "M",
        "ada:cdifPropertyPath": "#/schema:variableMeasured/schema:name"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Beam Current (nA)",
        "schema:valueName": "beamCurrent",
        "ada:dataType": "number",
        "schema:valueRequired": true,
        "schema:minValue": 1,
        "schema:maxValue": 200,
        "schema:unitText": "nA",
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Spectrometer",
        "schema:valueName": "spectrometer",
        "ada:dataType": "string",
        "schema:valueRequired": false,
        "ada:tier": "R"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Diffracting Crystal",
        "schema:valueName": "diffractingCrystal",
        "schema:inDefinedTermSet": {
          "@id": "https://vocab.onegeochemistry.org/epma/diffracting-crystals"
        },
        "ada:dataType": "string",
        "schema:valueRequired": true,
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "X-ray Line",
        "schema:valueName": "xrayLine",
        "schema:inDefinedTermSet": {
          "@id": "https://vocab.onegeochemistry.org/epma/xray-lines"
        },
        "ada:dataType": "string",
        "schema:valueRequired": true,
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Peak Counting Time (s)",
        "schema:valueName": "peakCountingTime",
        "ada:dataType": "number",
        "schema:valueRequired": true,
        "schema:minValue": 1,
        "schema:unitText": "seconds",
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Background Method",
        "schema:valueName": "backgroundMethod",
        "schema:inDefinedTermSet": {
          "@id": "https://vocab.onegeochemistry.org/epma/background-methods"
        },
        "ada:dataType": "string",
        "schema:valueRequired": true,
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Background Counting Time (s)",
        "schema:valueName": "backgroundCountingTime",
        "ada:dataType": "number",
        "schema:valueRequired": true,
        "schema:minValue": 1,
        "schema:unitText": "seconds",
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Calibration Standard Name",
        "schema:valueName": "calibrationStandardName",
        "ada:dataType": "string",
        "schema:valueRequired": true,
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Calibration Standard ID",
        "schema:valueName": "calibrationStandardID",
        "ada:dataType": "string",
        "schema:valueRequired": false,
        "ada:tier": "R"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Citation for Standard",
        "schema:valueName": "citationForStandard",
        "ada:dataType": "string",
        "schema:valueRequired": false,
        "ada:tier": "R"
      }
    ],
    "ada:defaultTargetSpecies": [
      "SiO2",
      "TiO2",
      "Al2O3",
      "Cr2O3",
      "FeOT",
      "MnO",
      "MgO",
      "CaO",
      "NiO"
    ]
  },
  "schema:relatedLink": []
}
```

#### ttl
```ttl
@prefix ada: <https://ada.astromat.org/metadata/> .
@prefix bios: <https://bioschemas.org/> .
@prefix dqv: <http://www.w3.org/ns/dqv#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix schema1: <http://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://registry.onegeochemistry.org/methods/nmnh-spinel-oxybar-v1> a schema1:Action,
        schema1:HowTo,
        prov:Plan,
        ada:TAPPDefinition,
        bios:LabProtocol ;
    schema1:actionProcess [ a schema1:HowTo ;
            schema1:name "EPMA WDS spinel oxybarometry workflow" ;
            schema1:step [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalProperty [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue 15 ;
                            schema1:name "Accelerating Voltage" ;
                            schema1:readonlyValue true ;
                            schema1:unitText "kV" ;
                            schema1:valueName "acceleratingVoltage" ;
                            schema1:valueRequired true ;
                            ada:category "Beam Conditions" ;
                            ada:dataType "number" ;
                            ada:fieldScope "method" ;
                            ada:tier "M" ],
                        [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue 40 ;
                            schema1:maxValue 200 ;
                            schema1:minValue 1 ;
                            schema1:name "Beam Current" ;
                            schema1:readonlyValue true ;
                            schema1:unitText "nA" ;
                            schema1:valueName "beamCurrent" ;
                            schema1:valueRequired true ;
                            ada:category "Beam Conditions" ;
                            ada:dataType "number" ;
                            ada:fieldScope "method" ;
                            ada:tier "M" ],
                        [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue "Focused beam" ;
                            schema1:inDefinedTermSet <https://vocab.onegeochemistry.org/epma/beam-modes> ;
                            schema1:name "Beam Diameter" ;
                            schema1:readonlyValue true ;
                            schema1:valueName "beamDiameter" ;
                            schema1:valueRequired true ;
                            ada:category "Beam Conditions" ;
                            ada:dataType "string" ;
                            ada:fieldScope "method" ;
                            ada:tier "M" ],
                        [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue "none" ;
                            schema1:name "Beam Raster" ;
                            schema1:readonlyValue true ;
                            schema1:valueName "beamRaster" ;
                            schema1:valueRequired false ;
                            ada:category "Beam Conditions" ;
                            ada:dataType "string" ;
                            ada:fieldScope "method" ;
                            ada:tier "R" ],
                        [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue "not applicable" ;
                            schema1:name "Beam Damage Minimization" ;
                            schema1:readonlyValue true ;
                            schema1:valueName "beamDamageMinimization" ;
                            schema1:valueRequired false ;
                            ada:category "Beam Conditions" ;
                            ada:dataType "string" ;
                            ada:fieldScope "method" ;
                            ada:tier "R" ] ;
                    schema1:description "Quantitative WDS analysis at 15 kV / 40 nA, focused beam. 5 spectrometers measuring SiO2, TiO2, Al2O3, Cr2O3, FeOT, MnO, MgO, CaO, NiO simultaneously." ;
                    schema1:name "WDS data acquisition" ;
                    schema1:position 3 ;
                    schema1:result <file:///github/workspace/#rawAnalyses> ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalProperty [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue "CITZAF" ;
                            schema1:inDefinedTermSet <https://vocab.onegeochemistry.org/epma/matrix-correction-models> ;
                            schema1:name "Matrix Correction Model" ;
                            schema1:propertyID <https://vocab.onegeochemistry.org/epma/matrix-correction> ;
                            schema1:readonlyValue true ;
                            schema1:valueName "matrixCorrectionModel" ;
                            schema1:valueRequired true ;
                            ada:category "Data Processing" ;
                            ada:dataType "string" ;
                            ada:fieldScope "method" ;
                            ada:tier "M" ] ;
                    schema1:description "Matrix correction using CITZAF. Fe3+/Î£Fe calculated from spinel stoichiometry using flank method calibrated against secondary spinel standards with known MÃ¶ssbauer Fe3+/Î£Fe ratios." ;
                    schema1:instrument [ a schema1:SoftwareApplication ;
                            schema1:additionalType <https://www.wikidata.org/entity/Q7397> ;
                            schema1:name "Probe for EPMA" ;
                            ada:toolRole "dataReduction" ] ;
                    schema1:name "Data processing" ;
                    schema1:object <file:///github/workspace/#rawAnalyses> ;
                    schema1:position 4 ;
                    schema1:result <file:///github/workspace/#quantifiedResults> ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalProperty [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue "Primary and secondary standards at start/end; subset run regularly during session." ;
                            schema1:name "Drift Correction" ;
                            schema1:readonlyValue false ;
                            schema1:valueName "driftCorrection" ;
                            schema1:valueRequired false ;
                            ada:category "Quality Control" ;
                            ada:dataType "string" ;
                            ada:fieldScope "session" ;
                            ada:tier "R" ] ;
                    schema1:description "Primary and secondary standards run at start and end of session; subset run regularly during session." ;
                    schema1:name "Quality control" ;
                    schema1:object <file:///github/workspace/#quantifiedResults> ;
                    schema1:position 5 ;
                    dqv:hasQualityMeasurement [ a dqv:QualityMeasurement ;
                            dqv:isMeasurementOf "analytical reproducibility" ;
                            dqv:value "Davis et al. (2017) report reproducibility on spinels PS211, PS212, OC231350, KLB8304" ] ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "Spinel-bearing peridotite samples mounted in epoxy, polished, and carbon coated." ;
                    schema1:name "Sample preparation" ;
                    schema1:position 1 ;
                    schema1:result <file:///github/workspace/#preparedMount> ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:description "Calibrate WDS spectrometers on primary Smithsonian standards. Verify with secondary spinel standards from Wood & Virgo (1989), Bryndzia & Wood (1990), and Ionov & Wood (1992)." ;
                    schema1:instrument [ a schema1:Product ;
                            schema1:additionalType <https://www.wikidata.org/entity/Q2356542> ;
                            schema1:citation "Davis et al. (2017), American Mineralogist." ;
                            schema1:identifier [ a schema1:PropertyValue ;
                                    schema1:propertyID "Smithsonian catalog" ;
                                    schema1:value "NMNH 114887" ] ;
                            schema1:name "Manganite" ;
                            ada:reagentRole "primaryStandard" ],
                        [ a schema1:Product ;
                            schema1:additionalType <https://www.wikidata.org/entity/Q2356542> ;
                            schema1:citation "Davis et al. (2017), American Mineralogist." ;
                            schema1:identifier [ a schema1:PropertyValue ;
                                    schema1:propertyID "Smithsonian catalog" ;
                                    schema1:value "NMNH 136041" ] ;
                            schema1:name "Spinel" ;
                            ada:reagentRole "primaryStandard" ],
                        [ a schema1:ChemicalSubstance ;
                            schema1:additionalType <https://www.wikidata.org/entity/Q2356542> ;
                            schema1:citation "Davis et al. (2017), American Mineralogist." ;
                            schema1:name "Wollastonite (synthetic, F.R. Boyd)" ;
                            ada:reagentRole "primaryStandard" ],
                        [ a schema1:Product ;
                            schema1:additionalType <https://www.wikidata.org/entity/Q2356542> ;
                            schema1:citation "Jarosewich et al. (1980), Geostandards Newsletter, 4(1): 43â€“47." ;
                            schema1:identifier [ a schema1:PropertyValue ;
                                    schema1:propertyID "Smithsonian catalog" ;
                                    schema1:value "NMNH 143965" ] ;
                            schema1:name "Kakanui Hornblende" ;
                            ada:reagentRole "primaryStandard" ],
                        [ a schema1:Product ;
                            schema1:additionalType <https://www.wikidata.org/entity/Q2356542> ;
                            schema1:citation "Jarosewich et al. (1980), Geostandards Newsletter, 4(1): 43â€“47." ;
                            schema1:identifier [ a schema1:PropertyValue ;
                                    schema1:propertyID "Smithsonian catalog" ;
                                    schema1:value "NMNH 111312/444" ] ;
                            schema1:name "San Carlos olivine" ;
                            ada:reagentRole "primaryStandard" ],
                        [ a schema1:Product ;
                            schema1:additionalType <https://www.wikidata.org/entity/Q2356542> ;
                            schema1:citation "Jarosewich et al. (1980), Geostandards Newsletter, 4(1): 43â€“47." ;
                            schema1:identifier [ a schema1:PropertyValue ;
                                    schema1:propertyID "Smithsonian catalog" ;
                                    schema1:value "NMNH 117075" ] ;
                            schema1:name "Tiebaghi Mine chromite" ;
                            ada:reagentRole "primaryStandard" ],
                        [ a schema1:Product ;
                            schema1:additionalType <https://www.wikidata.org/entity/Q2356542> ;
                            schema1:citation "Wood & Virgo (1989); Bryndzia & Wood (1990); Ionov & Wood (1992)." ;
                            schema1:description "Secondary spinel standards for Fe3+/Î£Fe calibration" ;
                            schema1:name "IO-5657, PS-216, Vi314-5, IM8703, DB8803-3, BAR8601-10, MO4334-14, KLB8320" ;
                            ada:reagentRole "secondaryStandard" ] ;
                    schema1:name "Instrument calibration" ;
                    schema1:object <file:///github/workspace/#preparedMount> ;
                    schema1:position 2 ] ] ;
    schema1:agent [ a schema1:Organization ;
            schema1:name "Smithsonian Institution, Department of Mineral Sciences" ] ;
    schema1:datePublished "2013-11-08" ;
    schema1:instrument [ a schema1:SoftwareApplication ;
            schema1:additionalType <https://www.wikidata.org/entity/Q7397> ;
            schema1:name "Probe for EPMA" ;
            ada:toolRole "acquisition" ],
        <https://example.org/nmnh-spinel-oxybar-v1/instrument/instrument> ;
    schema1:location [ a schema1:Place ;
            schema1:name "National Museum of Natural History, Smithsonian Institution" ] ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:inDefinedTermSet "https://vocab.onegeochemistry.org/techniques" ;
            schema1:name "EPMA-WDS" ] ;
    schema1:name "Spinel oxybarometry version 1" ;
    schema1:object [ a schema1:DefinedTerm ;
            schema1:inDefinedTermSet "https://vocab.onegeochemistry.org/materials" ;
            schema1:name "olivine" ],
        [ a schema1:DefinedTerm ;
            schema1:inDefinedTermSet "https://vocab.onegeochemistry.org/materials" ;
            schema1:name "orthopyroxene" ],
        [ a schema1:DefinedTerm ;
            schema1:inDefinedTermSet "https://vocab.onegeochemistry.org/materials" ;
            schema1:name "spinel" ] ;
    schema1:version "1.0" ;
    ada:methodParameters [ a schema1:PropertyValueSpecification ;
            schema1:defaultValue "No" ;
            schema1:inDefinedTermSet [ a schema1:DefinedTermSet ;
                    schema1:hasDefinedTerm [ a schema1:DefinedTerm ;
                            schema1:name "Yes" ;
                            schema1:termCode "Yes" ],
                        [ a schema1:DefinedTerm ;
                            schema1:name "No" ;
                            schema1:termCode "No" ] ;
                    schema1:name "EDS Utilization vocabulary" ] ;
            schema1:name "EDS Utilization" ;
            schema1:readonlyValue true ;
            schema1:valueName "edsUtilization" ;
            schema1:valueRequired true ;
            ada:category "Instrument & Software" ;
            ada:dataType "string" ;
            ada:fieldScope "method" ;
            ada:tier "M" ],
        [ a schema1:PropertyValueSpecification ;
            schema1:defaultValue "Yes" ;
            schema1:inDefinedTermSet [ a schema1:DefinedTermSet ;
                    schema1:hasDefinedTerm [ a schema1:DefinedTerm ;
                            schema1:name "No" ;
                            schema1:termCode "No" ],
                        [ a schema1:DefinedTerm ;
                            schema1:name "Yes" ;
                            schema1:termCode "Yes" ] ;
                    schema1:name "WDS Utilization vocabulary" ] ;
            schema1:name "WDS Utilization" ;
            schema1:readonlyValue true ;
            schema1:valueName "wdsUtilization" ;
            schema1:valueRequired true ;
            ada:category "Instrument & Software" ;
            ada:dataType "string" ;
            ada:fieldScope "method" ;
            ada:tier "M" ] ;
    ada:targetSpeciesTemplate [ ada:defaultTargetSpecies "Al2O3",
                "CaO",
                "Cr2O3",
                "FeOT",
                "MgO",
                "MnO",
                "NiO",
                "SiO2",
                "TiO2" ;
            ada:targetSpeciesColumns [ a schema1:PropertyValueSpecification ;
                    schema1:description "Each row in the analyte table identifies the analyzed constituent for that row (e.g. an oxide, element, or isotope). In the long run, values should come from a DefinedTermSet; for now they are strings." ;
                    schema1:name "Analysed Oxide/Element" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "targetSpecies" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:inDefinedTermSet <https://vocab.onegeochemistry.org/epma/background-methods> ;
                    schema1:name "Background Method" ;
                    schema1:valueName "backgroundMethod" ;
                    schema1:valueRequired true ;
                    ada:dataType "string" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:inDefinedTermSet <https://vocab.onegeochemistry.org/epma/diffracting-crystals> ;
                    schema1:name "Diffracting Crystal" ;
                    schema1:valueName "diffractingCrystal" ;
                    schema1:valueRequired true ;
                    ada:dataType "string" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:inDefinedTermSet <https://vocab.onegeochemistry.org/epma/xray-lines> ;
                    schema1:name "X-ray Line" ;
                    schema1:valueName "xrayLine" ;
                    schema1:valueRequired true ;
                    ada:dataType "string" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:maxValue 200 ;
                    schema1:minValue 1 ;
                    schema1:name "Beam Current (nA)" ;
                    schema1:unitText "nA" ;
                    schema1:valueName "beamCurrent" ;
                    schema1:valueRequired true ;
                    ada:dataType "number" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:minValue 1 ;
                    schema1:name "Background Counting Time (s)" ;
                    schema1:unitText "seconds" ;
                    schema1:valueName "backgroundCountingTime" ;
                    schema1:valueRequired true ;
                    ada:dataType "number" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:minValue 1 ;
                    schema1:name "Peak Counting Time (s)" ;
                    schema1:unitText "seconds" ;
                    schema1:valueName "peakCountingTime" ;
                    schema1:valueRequired true ;
                    ada:dataType "number" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:name "Calibration Standard ID" ;
                    schema1:valueName "calibrationStandardID" ;
                    schema1:valueRequired false ;
                    ada:dataType "string" ;
                    ada:tier "R" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:name "Calibration Standard Name" ;
                    schema1:valueName "calibrationStandardName" ;
                    schema1:valueRequired true ;
                    ada:dataType "string" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:name "Citation for Standard" ;
                    schema1:valueName "citationForStandard" ;
                    schema1:valueRequired false ;
                    ada:dataType "string" ;
                    ada:tier "R" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:name "Spectrometer" ;
                    schema1:valueName "spectrometer" ;
                    schema1:valueRequired false ;
                    ada:dataType "string" ;
                    ada:tier "R" ] ] .

<https://example.org/nmnh-spinel-oxybar-v1/instrument/instrument> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://manual.nexusformat.org/classes/base_classes/NXinstrument.html>,
        <https://www.wikidata.org/entity/Q3099911> ;
    schema1:hasPart <https://example.org/nmnh-spinel-oxybar-v1/instrument/instrument/part/WDS-Spectrometer> ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "JEOL" ] ;
    schema1:model [ a schema1:ProductModel ;
            schema1:name "JXA-8900" ] ;
    schema1:name "JEOL JXA-8900 Superprobe; JEOL JXA-8530F Hyperprobe" .

<https://example.org/nmnh-spinel-oxybar-v1/instrument/instrument/part/WDS-Spectrometer> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "WDS Spectrometer" ;
    schema1:description "5 WDS spectrometers with TAPx2, LiFx2, PETJ, LiFH." ;
    schema1:name "WDS Spectrometer Array" .


```


### LA-ICP-MS Volcanic Glass Trace Elements TAPP (UoC v1)
Laser ablation ICP-MS TAPP definition for trace elements in volcanic
glass from the University of Cologne. Demonstrates a non-EPMA technique
with a different workflow: sample prep, ICP-MS tuning, laser
calibration with NIST612/610/ATHO-G/StHs6/80-G standards, laser
ablation acquisition (193 nm excimer, point mode, 15-20 um spots),
Iolite 4 data reduction, and QC. Shows compound instrument
(laser + mass spec as schema:hasPart), isotope-based analyte
template, and TAPP-level funding/references.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "ada": "https://ada.astromat.org/metadata/",
    "ex": "https://example.org/",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "bios": "https://bioschemas.org/",
    "dqv": "http://www.w3.org/ns/dqv#",
    "prov": "http://www.w3.org/ns/prov#",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "nxs": "https://manual.nexusformat.org/classes/"
  },
  "@id": "https://registry.onegeochemistry.org/methods/uoc-laicpms-glass-v1",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "UoC volcanic glass trace elements v.1",
  "schema:identifier": "http://doi.org/10.60520/IEDA/114187",
  "schema:version": "1.0",
  "schema:datePublished": "2022-04-22",
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "LA-ICP-MS",
      "schema:description": "Laser Ablation Inductively Coupled Plasma Mass Spectrometry",
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques"
    }
  ],
  "schema:object": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "volcanic glass",
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/materials"
    }
  ],
  "schema:instrument": [
    {
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "ESI imageGEO193 laser + Thermo Fischer iCAP Q ICP-MS",
      "schema:hasPart": [
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "Laser Ablation System",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "ESI imageGEO193",
          "schema:description": "193 nm ArF excimer laser ablation system",
          "schema:manufacturer": {
            "@type": [
              "schema:Organization"
            ],
            "schema:name": "Elemental Scientific Lasers (ESI)"
          },
          "@id": "ex:uoc-laicpms-glass-v1/instrument/instrument/part/Laser-Ablation-System"
        },
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "ICPMS",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "Thermo Fischer iCAP Q",
          "schema:description": "Single-quadrupole ICP-MS",
          "schema:manufacturer": {
            "@type": [
              "schema:Organization"
            ],
            "schema:name": "Thermo Fisher Scientific"
          },
          "@id": "ex:uoc-laicpms-glass-v1/instrument/instrument/part/ICPMS"
        }
      ],
      "schema:additionalType": [
        {
          "@id": "nxs:base_classes/NXinstrument.html"
        },
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "@id": "ex:uoc-laicpms-glass-v1/instrument/instrument"
    },
    {
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:name": "Iolite",
      "schema:version": "4",
      "schema:url": "https://iolite-software.com/",
      "ada:toolRole": "dataReduction",
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "Geo-/Cosmochemistry lab, Institute of Geology and Mineralogy, University of Cologne, Germany"
  },
  "schema:agent": {
    "@type": [
      "schema:Organization"
    ],
    "schema:name": "University of Cologne, Institute of Geology and Mineralogy"
  },
  "ada:methodParameters": [
    {
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:name": "Internal Standard",
      "schema:valueName": "internalStandard",
      "ada:fieldScope": "method",
      "ada:category": "Calibration",
      "ada:dataType": "string",
      "schema:readonlyValue": true,
      "schema:valueRequired": true,
      "schema:defaultValue": "Si analyzed by EPMA or EDS",
      "schema:description": "Internal standard element and how its concentration is derived for each unknown.",
      "ada:tier": "M"
    },
    {
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:name": "Element Fractionation Correction",
      "schema:valueName": "elementFractionationCorrection",
      "ada:fieldScope": "method",
      "ada:category": "Data Processing",
      "ada:dataType": "string",
      "schema:readonlyValue": true,
      "schema:valueRequired": false,
      "schema:defaultValue": "No correction other than measurement relative to NIST612 and use of Si as internal standard",
      "ada:tier": "R"
    },
    {
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:name": "Calibration/QC/Unknown Sequence",
      "schema:valueName": "analysisSequenceRatio",
      "schema:description": "Ratio of calibration standard / QC standard / unknown analyses in a repeating block.",
      "ada:fieldScope": "session",
      "ada:category": "Quality Control",
      "ada:dataType": "string",
      "schema:readonlyValue": false,
      "schema:valueRequired": false,
      "schema:defaultValue": "2/4/15",
      "ada:tier": "R"
    },
    {
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:name": "Detection Limit Method",
      "schema:valueName": "detectionLimitMethod",
      "ada:fieldScope": "method",
      "ada:category": "Quality Control",
      "ada:dataType": "string",
      "schema:readonlyValue": true,
      "schema:valueRequired": false,
      "schema:defaultValue": "Sample individual LOD calculation according to Pettke et al. (2012)",
      "ada:tier": "R"
    }
  ],
  "schema:funding": [
    {
      "@type": [
        "schema:MonetaryGrant"
      ],
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:value": "DFG INST 216/1019-1 FUGG no. 665508"
      },
      "schema:funder": {
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "Deutsche Forschungsgemeinschaft (DFG)"
      }
    }
  ],
  "schema:relatedLink": [],
  "schema:actionProcess": {
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "LA-ICP-MS volcanic glass trace element workflow",
    "schema:step": [
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Sample preparation",
        "schema:position": 1,
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:description": "Volcanic glass shards or tephra grains mounted in epoxy, polished to expose flat surfaces, and carbon coated for prior EPMA analysis of major elements (Si used as internal standard).",
        "schema:result": {
          "@id": "#preparedMount"
        }
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "ICP-MS tuning and optimization",
        "schema:position": 2,
        "schema:description": "Tune ICP-MS using auto-tune function on line scan of NIST612. Optimize for maximum sensitivity while minimizing oxide production (ThO/Th ~0.7%).",
        "schema:additionalProperty": [
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "RF Power",
            "schema:valueName": "rfPower",
            "ada:fieldScope": "session",
            "ada:category": "ICP-MS Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": 1200,
            "schema:unitText": "W",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Carrier Gas (He) Flow Rate",
            "schema:valueName": "carrierGasHeFlowRate",
            "ada:fieldScope": "session",
            "ada:category": "ICP-MS Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": 0.9,
            "schema:unitText": "L/min",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Carrier Gas (Ar) Flow Rate",
            "schema:valueName": "carrierGasArFlowRate",
            "ada:fieldScope": "session",
            "ada:category": "ICP-MS Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": 0.8,
            "schema:unitText": "L/min",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Signal Smoothing",
            "schema:valueName": "signalSmoothing",
            "ada:fieldScope": "method",
            "ada:category": "ICP-MS Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": true,
            "schema:valueRequired": false,
            "schema:defaultValue": "Glass smoothing device",
            "ada:tier": "R"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Oxide Production (ThO/Th)",
            "schema:valueName": "oxideProduction",
            "ada:fieldScope": "session",
            "ada:category": "ICP-MS Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": "ca. 0.7%",
            "ada:tier": "M"
          }
        ]
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Laser ablation calibration",
        "schema:position": 3,
        "schema:description": "Calibrate using NIST612 as primary reference material. Verify with secondary standards NIST610, ATHO-G, and StHs6/80-G.",
        "schema:instrument": [
          {
            "@type": [
              "schema:DefinedTerm"
            ],
            "schema:name": "NIST SRM 612",
            "schema:description": "Trace Elements in Glass (nominal 50 ppm)",
            "ada:reagentRole": "primaryStandard",
            "schema:citation": "Jochum et al. (2011), Geostandards and Geoanalytical Research, 35(4): 397â€“429.",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:DefinedTerm"
            ],
            "schema:name": "NIST SRM 610",
            "schema:description": "Trace Elements in Glass (nominal 500 ppm)",
            "ada:reagentRole": "secondaryStandard",
            "schema:citation": "Jochum et al. (2011), Geostandards and Geoanalytical Research, 35(4): 397â€“429.",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:DefinedTerm"
            ],
            "schema:name": "ATHO-G",
            "schema:description": "MPI-DING Icelandic rhyolite glass",
            "ada:reagentRole": "secondaryStandard",
            "schema:citation": "Jochum et al. (2006), Geochemistry Geophysics Geosystems, 7(2).",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:DefinedTerm"
            ],
            "schema:name": "StHs6/80-G",
            "schema:description": "MPI-DING St. Helens dacite glass",
            "ada:reagentRole": "secondaryStandard",
            "schema:citation": "Jochum et al. (2006), Geochemistry Geophysics Geosystems, 7(2).",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          }
        ]
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Laser ablation data acquisition",
        "schema:position": 4,
        "schema:description": "Ablate sample in point mode with 15â€“20 um spot. 30 s gas blank followed by 40 s ablation. Helium carrier gas transports aerosol to ICP-MS via signal smoothing device.",
        "schema:object": {
          "@id": "#preparedMount"
        },
        "schema:additionalProperty": [
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Laser Wavelength",
            "schema:valueName": "laserWavelength",
            "ada:fieldScope": "method",
            "ada:category": "Laser Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": true,
            "schema:valueRequired": true,
            "schema:defaultValue": "193 nm (ArF excimer)",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Laser Spot Width",
            "schema:valueName": "laserSpotWidth",
            "ada:fieldScope": "session",
            "ada:category": "Laser Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": "15; 20",
            "schema:description": "Spot width in um; multiple values if varied during session.",
            "schema:unitText": "um",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Laser Spot Path Geometry",
            "schema:valueName": "laserSpotPathGeometry",
            "schema:inDefinedTermSet": {
              "@id": "https://vocab.onegeochemistry.org/laicpms/spot-geometries"
            },
            "ada:fieldScope": "session",
            "ada:category": "Laser Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": "point",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Laser Energy",
            "schema:valueName": "laserEnergy",
            "ada:fieldScope": "session",
            "ada:category": "Laser Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": 0.001,
            "schema:unitText": "mJ",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Laser Pulse Time",
            "schema:valueName": "laserPulseTime",
            "ada:fieldScope": "method",
            "ada:category": "Laser Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": true,
            "schema:valueRequired": true,
            "schema:defaultValue": "7 ns",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Repetition Rate",
            "schema:valueName": "repetitionRate",
            "ada:fieldScope": "session",
            "ada:category": "Laser Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": 5,
            "schema:unitText": "Hz",
            "ada:tier": "M"
          }
        ],
        "schema:result": {
          "@id": "#rawSignals"
        }
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:position": 5,
        "schema:description": "Process raw time-resolved signals in Iolite 4. Background subtraction using 30 s pre-ablation gas blank. Normalize to NIST612 with Si as internal standard. Calculate concentrations and sample-individual detection limits per Pettke et al. (2012).",
        "schema:object": {
          "@id": "#rawSignals"
        },
        "schema:result": {
          "@id": "#quantifiedConcentrations"
        },
        "schema:instrument": [
          {
            "@type": [
              "schema:SoftwareApplication"
            ],
            "schema:name": "Iolite",
            "schema:version": "4",
            "ada:toolRole": "dataReduction",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q7397"
              }
            ]
          }
        ]
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Quality control",
        "schema:position": 6,
        "schema:description": "Secondary standards (NIST610, ATHO-G, StHs6/80-G) analysed interspersed with unknowns in ratio 2 calibration / 4 QC / 15 unknowns. Drift monitored via repeated NIST612 analyses throughout session.",
        "schema:object": {
          "@id": "#quantifiedConcentrations"
        },
        "dqv:hasQualityMeasurement": [
          {
            "@type": [
              "dqv:QualityMeasurement"
            ],
            "dqv:isMeasurementOf": "oxide production",
            "dqv:value": "ThO/Th ca. 0.7%"
          },
          {
            "@type": [
              "dqv:QualityMeasurement"
            ],
            "dqv:isMeasurementOf": "detection limit method",
            "dqv:value": "Sample-individual LOD per Pettke et al. (2012)"
          }
        ]
      }
    ]
  },
  "ada:targetSpeciesTemplate": {
    "ada:targetSpeciesColumns": [
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Measured Isotope",
        "schema:valueName": "targetSpecies",
        "schema:description": "Element symbol with mass number (e.g. Si29, Ba138, U238).",
        "ada:dataType": "string",
        "schema:readonlyValue": true,
        "schema:valueRequired": true,
        "ada:tier": "M",
        "ada:cdifPropertyPath": "#/schema:variableMeasured/schema:name"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Spectrometer Dwell Time",
        "schema:valueName": "spectrometerDwellTime",
        "ada:dataType": "string",
        "schema:valueRequired": true,
        "schema:description": "Dwell time per isotope per sweep in seconds.",
        "schema:unitText": "seconds",
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Analysis Count Time",
        "schema:valueName": "analysisCountTime",
        "ada:dataType": "number",
        "schema:valueRequired": true,
        "schema:minValue": 1,
        "schema:description": "Total signal integration time during ablation in seconds.",
        "schema:unitText": "seconds",
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Background Count Time",
        "schema:valueName": "backgroundCountTime",
        "ada:dataType": "number",
        "schema:valueRequired": true,
        "schema:minValue": 1,
        "schema:description": "Gas blank measurement time before ablation in seconds.",
        "schema:unitText": "seconds",
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Detection Limit",
        "schema:valueName": "detectionLimit",
        "ada:dataType": "string",
        "schema:valueRequired": false,
        "schema:description": "Typical detection limit at 99% confidence (3-sigma).",
        "ada:tier": "R"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Detection Limit Unit",
        "schema:valueName": "detectionLimitUnit",
        "ada:dataType": "string",
        "schema:valueRequired": false,
        "ada:tier": "R",
        "schema:inDefinedTermSet": {
          "@type": "schema:DefinedTermSet",
          "schema:hasDefinedTerm": [
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "ppm",
              "schema:name": "ppm"
            },
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "ppb",
              "schema:name": "ppb"
            },
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "weight percent (%m/m)",
              "schema:name": "weight percent (%m/m)"
            }
          ],
          "schema:name": "Detection Limit Unit vocabulary"
        }
      }
    ],
    "ada:defaultTargetSpecies": [
      "Si29",
      "Ca43",
      "Rb85",
      "Sr88",
      "Y89",
      "Zr90",
      "Nb93",
      "Ba138",
      "La139",
      "Ce140",
      "Nd146",
      "Sm147",
      "Eu153",
      "Gd157",
      "Dy163",
      "Er166",
      "Yb172",
      "Lu175",
      "Hf178",
      "Th232",
      "U238"
    ]
  }
}

```

#### jsonld
```jsonld
{
  "@context": [
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/tappDefinition/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ada": "https://ada.astromat.org/metadata/",
      "ex": "https://example.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "dqv": "http://www.w3.org/ns/dqv#",
      "prov": "http://www.w3.org/ns/prov#",
      "skos": "http://www.w3.org/2004/02/skos/core#",
      "nxs": "https://manual.nexusformat.org/classes/"
    }
  ],
  "@id": "https://registry.onegeochemistry.org/methods/uoc-laicpms-glass-v1",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "UoC volcanic glass trace elements v.1",
  "schema:identifier": "http://doi.org/10.60520/IEDA/114187",
  "schema:version": "1.0",
  "schema:datePublished": "2022-04-22",
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "LA-ICP-MS",
      "schema:description": "Laser Ablation Inductively Coupled Plasma Mass Spectrometry",
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques"
    }
  ],
  "schema:object": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "volcanic glass",
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/materials"
    }
  ],
  "schema:instrument": [
    {
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "ESI imageGEO193 laser + Thermo Fischer iCAP Q ICP-MS",
      "schema:hasPart": [
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "Laser Ablation System",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "ESI imageGEO193",
          "schema:description": "193 nm ArF excimer laser ablation system",
          "schema:manufacturer": {
            "@type": [
              "schema:Organization"
            ],
            "schema:name": "Elemental Scientific Lasers (ESI)"
          },
          "@id": "ex:uoc-laicpms-glass-v1/instrument/instrument/part/Laser-Ablation-System"
        },
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "ICPMS",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "Thermo Fischer iCAP Q",
          "schema:description": "Single-quadrupole ICP-MS",
          "schema:manufacturer": {
            "@type": [
              "schema:Organization"
            ],
            "schema:name": "Thermo Fisher Scientific"
          },
          "@id": "ex:uoc-laicpms-glass-v1/instrument/instrument/part/ICPMS"
        }
      ],
      "schema:additionalType": [
        {
          "@id": "nxs:base_classes/NXinstrument.html"
        },
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "@id": "ex:uoc-laicpms-glass-v1/instrument/instrument"
    },
    {
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:name": "Iolite",
      "schema:version": "4",
      "schema:url": "https://iolite-software.com/",
      "ada:toolRole": "dataReduction",
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "Geo-/Cosmochemistry lab, Institute of Geology and Mineralogy, University of Cologne, Germany"
  },
  "schema:agent": {
    "@type": [
      "schema:Organization"
    ],
    "schema:name": "University of Cologne, Institute of Geology and Mineralogy"
  },
  "ada:methodParameters": [
    {
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:name": "Internal Standard",
      "schema:valueName": "internalStandard",
      "ada:fieldScope": "method",
      "ada:category": "Calibration",
      "ada:dataType": "string",
      "schema:readonlyValue": true,
      "schema:valueRequired": true,
      "schema:defaultValue": "Si analyzed by EPMA or EDS",
      "schema:description": "Internal standard element and how its concentration is derived for each unknown.",
      "ada:tier": "M"
    },
    {
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:name": "Element Fractionation Correction",
      "schema:valueName": "elementFractionationCorrection",
      "ada:fieldScope": "method",
      "ada:category": "Data Processing",
      "ada:dataType": "string",
      "schema:readonlyValue": true,
      "schema:valueRequired": false,
      "schema:defaultValue": "No correction other than measurement relative to NIST612 and use of Si as internal standard",
      "ada:tier": "R"
    },
    {
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:name": "Calibration/QC/Unknown Sequence",
      "schema:valueName": "analysisSequenceRatio",
      "schema:description": "Ratio of calibration standard / QC standard / unknown analyses in a repeating block.",
      "ada:fieldScope": "session",
      "ada:category": "Quality Control",
      "ada:dataType": "string",
      "schema:readonlyValue": false,
      "schema:valueRequired": false,
      "schema:defaultValue": "2/4/15",
      "ada:tier": "R"
    },
    {
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:name": "Detection Limit Method",
      "schema:valueName": "detectionLimitMethod",
      "ada:fieldScope": "method",
      "ada:category": "Quality Control",
      "ada:dataType": "string",
      "schema:readonlyValue": true,
      "schema:valueRequired": false,
      "schema:defaultValue": "Sample individual LOD calculation according to Pettke et al. (2012)",
      "ada:tier": "R"
    }
  ],
  "schema:funding": [
    {
      "@type": [
        "schema:MonetaryGrant"
      ],
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:value": "DFG INST 216/1019-1 FUGG no. 665508"
      },
      "schema:funder": {
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "Deutsche Forschungsgemeinschaft (DFG)"
      }
    }
  ],
  "schema:relatedLink": [],
  "schema:actionProcess": {
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "LA-ICP-MS volcanic glass trace element workflow",
    "schema:step": [
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Sample preparation",
        "schema:position": 1,
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:description": "Volcanic glass shards or tephra grains mounted in epoxy, polished to expose flat surfaces, and carbon coated for prior EPMA analysis of major elements (Si used as internal standard).",
        "schema:result": {
          "@id": "#preparedMount"
        }
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "ICP-MS tuning and optimization",
        "schema:position": 2,
        "schema:description": "Tune ICP-MS using auto-tune function on line scan of NIST612. Optimize for maximum sensitivity while minimizing oxide production (ThO/Th ~0.7%).",
        "schema:additionalProperty": [
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "RF Power",
            "schema:valueName": "rfPower",
            "ada:fieldScope": "session",
            "ada:category": "ICP-MS Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": 1200,
            "schema:unitText": "W",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Carrier Gas (He) Flow Rate",
            "schema:valueName": "carrierGasHeFlowRate",
            "ada:fieldScope": "session",
            "ada:category": "ICP-MS Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": 0.9,
            "schema:unitText": "L/min",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Carrier Gas (Ar) Flow Rate",
            "schema:valueName": "carrierGasArFlowRate",
            "ada:fieldScope": "session",
            "ada:category": "ICP-MS Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": 0.8,
            "schema:unitText": "L/min",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Signal Smoothing",
            "schema:valueName": "signalSmoothing",
            "ada:fieldScope": "method",
            "ada:category": "ICP-MS Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": true,
            "schema:valueRequired": false,
            "schema:defaultValue": "Glass smoothing device",
            "ada:tier": "R"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Oxide Production (ThO/Th)",
            "schema:valueName": "oxideProduction",
            "ada:fieldScope": "session",
            "ada:category": "ICP-MS Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": "ca. 0.7%",
            "ada:tier": "M"
          }
        ]
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Laser ablation calibration",
        "schema:position": 3,
        "schema:description": "Calibrate using NIST612 as primary reference material. Verify with secondary standards NIST610, ATHO-G, and StHs6/80-G.",
        "schema:instrument": [
          {
            "@type": [
              "schema:DefinedTerm"
            ],
            "schema:name": "NIST SRM 612",
            "schema:description": "Trace Elements in Glass (nominal 50 ppm)",
            "ada:reagentRole": "primaryStandard",
            "schema:citation": "Jochum et al. (2011), Geostandards and Geoanalytical Research, 35(4): 397\u00e2\u20ac\u201c429.",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:DefinedTerm"
            ],
            "schema:name": "NIST SRM 610",
            "schema:description": "Trace Elements in Glass (nominal 500 ppm)",
            "ada:reagentRole": "secondaryStandard",
            "schema:citation": "Jochum et al. (2011), Geostandards and Geoanalytical Research, 35(4): 397\u00e2\u20ac\u201c429.",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:DefinedTerm"
            ],
            "schema:name": "ATHO-G",
            "schema:description": "MPI-DING Icelandic rhyolite glass",
            "ada:reagentRole": "secondaryStandard",
            "schema:citation": "Jochum et al. (2006), Geochemistry Geophysics Geosystems, 7(2).",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:DefinedTerm"
            ],
            "schema:name": "StHs6/80-G",
            "schema:description": "MPI-DING St. Helens dacite glass",
            "ada:reagentRole": "secondaryStandard",
            "schema:citation": "Jochum et al. (2006), Geochemistry Geophysics Geosystems, 7(2).",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          }
        ]
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Laser ablation data acquisition",
        "schema:position": 4,
        "schema:description": "Ablate sample in point mode with 15\u00e2\u20ac\u201c20 um spot. 30 s gas blank followed by 40 s ablation. Helium carrier gas transports aerosol to ICP-MS via signal smoothing device.",
        "schema:object": {
          "@id": "#preparedMount"
        },
        "schema:additionalProperty": [
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Laser Wavelength",
            "schema:valueName": "laserWavelength",
            "ada:fieldScope": "method",
            "ada:category": "Laser Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": true,
            "schema:valueRequired": true,
            "schema:defaultValue": "193 nm (ArF excimer)",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Laser Spot Width",
            "schema:valueName": "laserSpotWidth",
            "ada:fieldScope": "session",
            "ada:category": "Laser Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": "15; 20",
            "schema:description": "Spot width in um; multiple values if varied during session.",
            "schema:unitText": "um",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Laser Spot Path Geometry",
            "schema:valueName": "laserSpotPathGeometry",
            "schema:inDefinedTermSet": {
              "@id": "https://vocab.onegeochemistry.org/laicpms/spot-geometries"
            },
            "ada:fieldScope": "session",
            "ada:category": "Laser Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": "point",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Laser Energy",
            "schema:valueName": "laserEnergy",
            "ada:fieldScope": "session",
            "ada:category": "Laser Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": 0.001,
            "schema:unitText": "mJ",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Laser Pulse Time",
            "schema:valueName": "laserPulseTime",
            "ada:fieldScope": "method",
            "ada:category": "Laser Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": true,
            "schema:valueRequired": true,
            "schema:defaultValue": "7 ns",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Repetition Rate",
            "schema:valueName": "repetitionRate",
            "ada:fieldScope": "session",
            "ada:category": "Laser Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": 5,
            "schema:unitText": "Hz",
            "ada:tier": "M"
          }
        ],
        "schema:result": {
          "@id": "#rawSignals"
        }
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:position": 5,
        "schema:description": "Process raw time-resolved signals in Iolite 4. Background subtraction using 30 s pre-ablation gas blank. Normalize to NIST612 with Si as internal standard. Calculate concentrations and sample-individual detection limits per Pettke et al. (2012).",
        "schema:object": {
          "@id": "#rawSignals"
        },
        "schema:result": {
          "@id": "#quantifiedConcentrations"
        },
        "schema:instrument": [
          {
            "@type": [
              "schema:SoftwareApplication"
            ],
            "schema:name": "Iolite",
            "schema:version": "4",
            "ada:toolRole": "dataReduction",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q7397"
              }
            ]
          }
        ]
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Quality control",
        "schema:position": 6,
        "schema:description": "Secondary standards (NIST610, ATHO-G, StHs6/80-G) analysed interspersed with unknowns in ratio 2 calibration / 4 QC / 15 unknowns. Drift monitored via repeated NIST612 analyses throughout session.",
        "schema:object": {
          "@id": "#quantifiedConcentrations"
        },
        "dqv:hasQualityMeasurement": [
          {
            "@type": [
              "dqv:QualityMeasurement"
            ],
            "dqv:isMeasurementOf": "oxide production",
            "dqv:value": "ThO/Th ca. 0.7%"
          },
          {
            "@type": [
              "dqv:QualityMeasurement"
            ],
            "dqv:isMeasurementOf": "detection limit method",
            "dqv:value": "Sample-individual LOD per Pettke et al. (2012)"
          }
        ]
      }
    ]
  },
  "ada:targetSpeciesTemplate": {
    "ada:targetSpeciesColumns": [
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Measured Isotope",
        "schema:valueName": "targetSpecies",
        "schema:description": "Element symbol with mass number (e.g. Si29, Ba138, U238).",
        "ada:dataType": "string",
        "schema:readonlyValue": true,
        "schema:valueRequired": true,
        "ada:tier": "M",
        "ada:cdifPropertyPath": "#/schema:variableMeasured/schema:name"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Spectrometer Dwell Time",
        "schema:valueName": "spectrometerDwellTime",
        "ada:dataType": "string",
        "schema:valueRequired": true,
        "schema:description": "Dwell time per isotope per sweep in seconds.",
        "schema:unitText": "seconds",
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Analysis Count Time",
        "schema:valueName": "analysisCountTime",
        "ada:dataType": "number",
        "schema:valueRequired": true,
        "schema:minValue": 1,
        "schema:description": "Total signal integration time during ablation in seconds.",
        "schema:unitText": "seconds",
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Background Count Time",
        "schema:valueName": "backgroundCountTime",
        "ada:dataType": "number",
        "schema:valueRequired": true,
        "schema:minValue": 1,
        "schema:description": "Gas blank measurement time before ablation in seconds.",
        "schema:unitText": "seconds",
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Detection Limit",
        "schema:valueName": "detectionLimit",
        "ada:dataType": "string",
        "schema:valueRequired": false,
        "schema:description": "Typical detection limit at 99% confidence (3-sigma).",
        "ada:tier": "R"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Detection Limit Unit",
        "schema:valueName": "detectionLimitUnit",
        "ada:dataType": "string",
        "schema:valueRequired": false,
        "ada:tier": "R",
        "schema:inDefinedTermSet": {
          "@type": "schema:DefinedTermSet",
          "schema:hasDefinedTerm": [
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "ppm",
              "schema:name": "ppm"
            },
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "ppb",
              "schema:name": "ppb"
            },
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "weight percent (%m/m)",
              "schema:name": "weight percent (%m/m)"
            }
          ],
          "schema:name": "Detection Limit Unit vocabulary"
        }
      }
    ],
    "ada:defaultTargetSpecies": [
      "Si29",
      "Ca43",
      "Rb85",
      "Sr88",
      "Y89",
      "Zr90",
      "Nb93",
      "Ba138",
      "La139",
      "Ce140",
      "Nd146",
      "Sm147",
      "Eu153",
      "Gd157",
      "Dy163",
      "Er166",
      "Yb172",
      "Lu175",
      "Hf178",
      "Th232",
      "U238"
    ]
  }
}
```

#### ttl
```ttl
@prefix ada: <https://ada.astromat.org/metadata/> .
@prefix bios: <https://bioschemas.org/> .
@prefix dqv: <http://www.w3.org/ns/dqv#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix schema1: <http://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://registry.onegeochemistry.org/methods/uoc-laicpms-glass-v1> a schema1:Action,
        schema1:HowTo,
        prov:Plan,
        ada:TAPPDefinition,
        bios:LabProtocol ;
    schema1:actionProcess [ a schema1:HowTo ;
            schema1:name "LA-ICP-MS volcanic glass trace element workflow" ;
            schema1:step [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalProperty [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue 1e-03 ;
                            schema1:name "Laser Energy" ;
                            schema1:readonlyValue false ;
                            schema1:unitText "mJ" ;
                            schema1:valueName "laserEnergy" ;
                            schema1:valueRequired true ;
                            ada:category "Laser Conditions" ;
                            ada:dataType "number" ;
                            ada:fieldScope "session" ;
                            ada:tier "M" ],
                        [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue "point" ;
                            schema1:inDefinedTermSet <https://vocab.onegeochemistry.org/laicpms/spot-geometries> ;
                            schema1:name "Laser Spot Path Geometry" ;
                            schema1:readonlyValue false ;
                            schema1:valueName "laserSpotPathGeometry" ;
                            schema1:valueRequired true ;
                            ada:category "Laser Conditions" ;
                            ada:dataType "string" ;
                            ada:fieldScope "session" ;
                            ada:tier "M" ],
                        [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue "15; 20" ;
                            schema1:description "Spot width in um; multiple values if varied during session." ;
                            schema1:name "Laser Spot Width" ;
                            schema1:readonlyValue false ;
                            schema1:unitText "um" ;
                            schema1:valueName "laserSpotWidth" ;
                            schema1:valueRequired true ;
                            ada:category "Laser Conditions" ;
                            ada:dataType "string" ;
                            ada:fieldScope "session" ;
                            ada:tier "M" ],
                        [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue "193 nm (ArF excimer)" ;
                            schema1:name "Laser Wavelength" ;
                            schema1:readonlyValue true ;
                            schema1:valueName "laserWavelength" ;
                            schema1:valueRequired true ;
                            ada:category "Laser Conditions" ;
                            ada:dataType "string" ;
                            ada:fieldScope "method" ;
                            ada:tier "M" ],
                        [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue 5 ;
                            schema1:name "Repetition Rate" ;
                            schema1:readonlyValue false ;
                            schema1:unitText "Hz" ;
                            schema1:valueName "repetitionRate" ;
                            schema1:valueRequired true ;
                            ada:category "Laser Conditions" ;
                            ada:dataType "number" ;
                            ada:fieldScope "session" ;
                            ada:tier "M" ],
                        [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue "7 ns" ;
                            schema1:name "Laser Pulse Time" ;
                            schema1:readonlyValue true ;
                            schema1:valueName "laserPulseTime" ;
                            schema1:valueRequired true ;
                            ada:category "Laser Conditions" ;
                            ada:dataType "string" ;
                            ada:fieldScope "method" ;
                            ada:tier "M" ] ;
                    schema1:description "Ablate sample in point mode with 15â€“20 um spot. 30 s gas blank followed by 40 s ablation. Helium carrier gas transports aerosol to ICP-MS via signal smoothing device." ;
                    schema1:name "Laser ablation data acquisition" ;
                    schema1:object <file:///github/workspace/#preparedMount> ;
                    schema1:position 4 ;
                    schema1:result <file:///github/workspace/#rawSignals> ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalProperty [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue "ca. 0.7%" ;
                            schema1:name "Oxide Production (ThO/Th)" ;
                            schema1:readonlyValue false ;
                            schema1:valueName "oxideProduction" ;
                            schema1:valueRequired true ;
                            ada:category "ICP-MS Conditions" ;
                            ada:dataType "string" ;
                            ada:fieldScope "session" ;
                            ada:tier "M" ],
                        [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue 8e-01 ;
                            schema1:name "Carrier Gas (Ar) Flow Rate" ;
                            schema1:readonlyValue false ;
                            schema1:unitText "L/min" ;
                            schema1:valueName "carrierGasArFlowRate" ;
                            schema1:valueRequired true ;
                            ada:category "ICP-MS Conditions" ;
                            ada:dataType "number" ;
                            ada:fieldScope "session" ;
                            ada:tier "M" ],
                        [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue 9e-01 ;
                            schema1:name "Carrier Gas (He) Flow Rate" ;
                            schema1:readonlyValue false ;
                            schema1:unitText "L/min" ;
                            schema1:valueName "carrierGasHeFlowRate" ;
                            schema1:valueRequired true ;
                            ada:category "ICP-MS Conditions" ;
                            ada:dataType "number" ;
                            ada:fieldScope "session" ;
                            ada:tier "M" ],
                        [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue 1200 ;
                            schema1:name "RF Power" ;
                            schema1:readonlyValue false ;
                            schema1:unitText "W" ;
                            schema1:valueName "rfPower" ;
                            schema1:valueRequired true ;
                            ada:category "ICP-MS Conditions" ;
                            ada:dataType "number" ;
                            ada:fieldScope "session" ;
                            ada:tier "M" ],
                        [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue "Glass smoothing device" ;
                            schema1:name "Signal Smoothing" ;
                            schema1:readonlyValue true ;
                            schema1:valueName "signalSmoothing" ;
                            schema1:valueRequired false ;
                            ada:category "ICP-MS Conditions" ;
                            ada:dataType "string" ;
                            ada:fieldScope "method" ;
                            ada:tier "R" ] ;
                    schema1:description "Tune ICP-MS using auto-tune function on line scan of NIST612. Optimize for maximum sensitivity while minimizing oxide production (ThO/Th ~0.7%)." ;
                    schema1:name "ICP-MS tuning and optimization" ;
                    schema1:position 2 ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "Volcanic glass shards or tephra grains mounted in epoxy, polished to expose flat surfaces, and carbon coated for prior EPMA analysis of major elements (Si used as internal standard)." ;
                    schema1:name "Sample preparation" ;
                    schema1:position 1 ;
                    schema1:result <file:///github/workspace/#preparedMount> ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:description "Calibrate using NIST612 as primary reference material. Verify with secondary standards NIST610, ATHO-G, and StHs6/80-G." ;
                    schema1:instrument [ a schema1:DefinedTerm ;
                            schema1:additionalType <https://www.wikidata.org/entity/Q2356542> ;
                            schema1:citation "Jochum et al. (2006), Geochemistry Geophysics Geosystems, 7(2)." ;
                            schema1:description "MPI-DING Icelandic rhyolite glass" ;
                            schema1:name "ATHO-G" ;
                            ada:reagentRole "secondaryStandard" ],
                        [ a schema1:DefinedTerm ;
                            schema1:additionalType <https://www.wikidata.org/entity/Q2356542> ;
                            schema1:citation "Jochum et al. (2006), Geochemistry Geophysics Geosystems, 7(2)." ;
                            schema1:description "MPI-DING St. Helens dacite glass" ;
                            schema1:name "StHs6/80-G" ;
                            ada:reagentRole "secondaryStandard" ],
                        [ a schema1:DefinedTerm ;
                            schema1:additionalType <https://www.wikidata.org/entity/Q2356542> ;
                            schema1:citation "Jochum et al. (2011), Geostandards and Geoanalytical Research, 35(4): 397â€“429." ;
                            schema1:description "Trace Elements in Glass (nominal 50 ppm)" ;
                            schema1:name "NIST SRM 612" ;
                            ada:reagentRole "primaryStandard" ],
                        [ a schema1:DefinedTerm ;
                            schema1:additionalType <https://www.wikidata.org/entity/Q2356542> ;
                            schema1:citation "Jochum et al. (2011), Geostandards and Geoanalytical Research, 35(4): 397â€“429." ;
                            schema1:description "Trace Elements in Glass (nominal 500 ppm)" ;
                            schema1:name "NIST SRM 610" ;
                            ada:reagentRole "secondaryStandard" ] ;
                    schema1:name "Laser ablation calibration" ;
                    schema1:position 3 ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:description "Process raw time-resolved signals in Iolite 4. Background subtraction using 30 s pre-ablation gas blank. Normalize to NIST612 with Si as internal standard. Calculate concentrations and sample-individual detection limits per Pettke et al. (2012)." ;
                    schema1:instrument [ a schema1:SoftwareApplication ;
                            schema1:additionalType <https://www.wikidata.org/entity/Q7397> ;
                            schema1:name "Iolite" ;
                            schema1:version "4" ;
                            ada:toolRole "dataReduction" ] ;
                    schema1:name "Data processing" ;
                    schema1:object <file:///github/workspace/#rawSignals> ;
                    schema1:position 5 ;
                    schema1:result <file:///github/workspace/#quantifiedConcentrations> ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:description "Secondary standards (NIST610, ATHO-G, StHs6/80-G) analysed interspersed with unknowns in ratio 2 calibration / 4 QC / 15 unknowns. Drift monitored via repeated NIST612 analyses throughout session." ;
                    schema1:name "Quality control" ;
                    schema1:object <file:///github/workspace/#quantifiedConcentrations> ;
                    schema1:position 6 ;
                    dqv:hasQualityMeasurement [ a dqv:QualityMeasurement ;
                            dqv:isMeasurementOf "detection limit method" ;
                            dqv:value "Sample-individual LOD per Pettke et al. (2012)" ],
                        [ a dqv:QualityMeasurement ;
                            dqv:isMeasurementOf "oxide production" ;
                            dqv:value "ThO/Th ca. 0.7%" ] ] ] ;
    schema1:agent [ a schema1:Organization ;
            schema1:name "University of Cologne, Institute of Geology and Mineralogy" ] ;
    schema1:datePublished "2022-04-22" ;
    schema1:funding [ a schema1:MonetaryGrant ;
            schema1:funder [ a schema1:Organization ;
                    schema1:name "Deutsche Forschungsgemeinschaft (DFG)" ] ;
            schema1:identifier [ a schema1:PropertyValue ;
                    schema1:value "DFG INST 216/1019-1 FUGG no. 665508" ] ] ;
    schema1:identifier "http://doi.org/10.60520/IEDA/114187" ;
    schema1:instrument [ a schema1:SoftwareApplication ;
            schema1:additionalType <https://www.wikidata.org/entity/Q7397> ;
            schema1:name "Iolite" ;
            schema1:url "https://iolite-software.com/" ;
            schema1:version "4" ;
            ada:toolRole "dataReduction" ],
        <https://example.org/uoc-laicpms-glass-v1/instrument/instrument> ;
    schema1:location [ a schema1:Place ;
            schema1:name "Geo-/Cosmochemistry lab, Institute of Geology and Mineralogy, University of Cologne, Germany" ] ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:description "Laser Ablation Inductively Coupled Plasma Mass Spectrometry" ;
            schema1:inDefinedTermSet "https://vocab.onegeochemistry.org/techniques" ;
            schema1:name "LA-ICP-MS" ] ;
    schema1:name "UoC volcanic glass trace elements v.1" ;
    schema1:object [ a schema1:DefinedTerm ;
            schema1:inDefinedTermSet "https://vocab.onegeochemistry.org/materials" ;
            schema1:name "volcanic glass" ] ;
    schema1:version "1.0" ;
    ada:methodParameters [ a schema1:PropertyValueSpecification ;
            schema1:defaultValue "2/4/15" ;
            schema1:description "Ratio of calibration standard / QC standard / unknown analyses in a repeating block." ;
            schema1:name "Calibration/QC/Unknown Sequence" ;
            schema1:readonlyValue false ;
            schema1:valueName "analysisSequenceRatio" ;
            schema1:valueRequired false ;
            ada:category "Quality Control" ;
            ada:dataType "string" ;
            ada:fieldScope "session" ;
            ada:tier "R" ],
        [ a schema1:PropertyValueSpecification ;
            schema1:defaultValue "No correction other than measurement relative to NIST612 and use of Si as internal standard" ;
            schema1:name "Element Fractionation Correction" ;
            schema1:readonlyValue true ;
            schema1:valueName "elementFractionationCorrection" ;
            schema1:valueRequired false ;
            ada:category "Data Processing" ;
            ada:dataType "string" ;
            ada:fieldScope "method" ;
            ada:tier "R" ],
        [ a schema1:PropertyValueSpecification ;
            schema1:defaultValue "Sample individual LOD calculation according to Pettke et al. (2012)" ;
            schema1:name "Detection Limit Method" ;
            schema1:readonlyValue true ;
            schema1:valueName "detectionLimitMethod" ;
            schema1:valueRequired false ;
            ada:category "Quality Control" ;
            ada:dataType "string" ;
            ada:fieldScope "method" ;
            ada:tier "R" ],
        [ a schema1:PropertyValueSpecification ;
            schema1:defaultValue "Si analyzed by EPMA or EDS" ;
            schema1:description "Internal standard element and how its concentration is derived for each unknown." ;
            schema1:name "Internal Standard" ;
            schema1:readonlyValue true ;
            schema1:valueName "internalStandard" ;
            schema1:valueRequired true ;
            ada:category "Calibration" ;
            ada:dataType "string" ;
            ada:fieldScope "method" ;
            ada:tier "M" ] ;
    ada:targetSpeciesTemplate [ ada:defaultTargetSpecies "Ba138",
                "Ca43",
                "Ce140",
                "Dy163",
                "Er166",
                "Eu153",
                "Gd157",
                "Hf178",
                "La139",
                "Lu175",
                "Nb93",
                "Nd146",
                "Rb85",
                "Si29",
                "Sm147",
                "Sr88",
                "Th232",
                "U238",
                "Y89",
                "Yb172",
                "Zr90" ;
            ada:targetSpeciesColumns [ a schema1:PropertyValueSpecification ;
                    schema1:description "Dwell time per isotope per sweep in seconds." ;
                    schema1:name "Spectrometer Dwell Time" ;
                    schema1:unitText "seconds" ;
                    schema1:valueName "spectrometerDwellTime" ;
                    schema1:valueRequired true ;
                    ada:dataType "string" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:description "Element symbol with mass number (e.g. Si29, Ba138, U238)." ;
                    schema1:name "Measured Isotope" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "targetSpecies" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:description "Gas blank measurement time before ablation in seconds." ;
                    schema1:minValue 1 ;
                    schema1:name "Background Count Time" ;
                    schema1:unitText "seconds" ;
                    schema1:valueName "backgroundCountTime" ;
                    schema1:valueRequired true ;
                    ada:dataType "number" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:description "Total signal integration time during ablation in seconds." ;
                    schema1:minValue 1 ;
                    schema1:name "Analysis Count Time" ;
                    schema1:unitText "seconds" ;
                    schema1:valueName "analysisCountTime" ;
                    schema1:valueRequired true ;
                    ada:dataType "number" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:description "Typical detection limit at 99% confidence (3-sigma)." ;
                    schema1:name "Detection Limit" ;
                    schema1:valueName "detectionLimit" ;
                    schema1:valueRequired false ;
                    ada:dataType "string" ;
                    ada:tier "R" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:inDefinedTermSet [ a schema1:DefinedTermSet ;
                            schema1:hasDefinedTerm [ a schema1:DefinedTerm ;
                                    schema1:name "ppb" ;
                                    schema1:termCode "ppb" ],
                                [ a schema1:DefinedTerm ;
                                    schema1:name "ppm" ;
                                    schema1:termCode "ppm" ],
                                [ a schema1:DefinedTerm ;
                                    schema1:name "weight percent (%m/m)" ;
                                    schema1:termCode "weight percent (%m/m)" ] ;
                            schema1:name "Detection Limit Unit vocabulary" ] ;
                    schema1:name "Detection Limit Unit" ;
                    schema1:valueName "detectionLimitUnit" ;
                    schema1:valueRequired false ;
                    ada:dataType "string" ;
                    ada:tier "R" ] ] .

<https://example.org/uoc-laicpms-glass-v1/instrument/instrument> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://manual.nexusformat.org/classes/base_classes/NXinstrument.html>,
        <https://www.wikidata.org/entity/Q3099911> ;
    schema1:hasPart <https://example.org/uoc-laicpms-glass-v1/instrument/instrument/part/ICPMS>,
        <https://example.org/uoc-laicpms-glass-v1/instrument/instrument/part/Laser-Ablation-System> ;
    schema1:name "ESI imageGEO193 laser + Thermo Fischer iCAP Q ICP-MS" .

<https://example.org/uoc-laicpms-glass-v1/instrument/instrument/part/ICPMS> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "ICPMS" ;
    schema1:description "Single-quadrupole ICP-MS" ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "Thermo Fisher Scientific" ] ;
    schema1:name "Thermo Fischer iCAP Q" .

<https://example.org/uoc-laicpms-glass-v1/instrument/instrument/part/Laser-Ablation-System> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "Laser Ablation System" ;
    schema1:description "193 nm ArF excimer laser ablation system" ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "Elemental Scientific Lasers (ESI)" ] ;
    schema1:name "ESI imageGEO193" .


```


### All-properties reference instance (synthetic)
Every property tappDefinition allows, populated - the file to read when asking
"what may a TAPP contain?". Generated from resolvedSchema.json and populated
with values mined from the publication-derived examples, so the shapes are the
schema's and the content is real: six analyte columns, the six-step workflow,
real instruments and calibration standards.

Note ada:defaultTargetSpecies here: the schema allows a bare string OR a
schema:DefinedTerm identifying the analyte. Per-analyte column VALUES are not
members of that array.

Synthetic, so it describes no real laboratory procedure and must not be cited
as one.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "ada": "https://ada.astromat.org/metadata/",
    "ex": "https://example.org/",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "bios": "https://bioschemas.org/",
    "dqv": "http://www.w3.org/ns/dqv#",
    "prov": "http://www.w3.org/ns/prov#",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "nxs": "https://manual.nexusformat.org/classes/"
  },
  "@id": "https://registry.onegeochemistry.org/methods/concord-glass-v1-0-6",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "CU routine tephra glass version 1.0 with 6nA",
  "schema:identifier": {
    "@type": [
      "schema:PropertyValue"
    ],
    "schema:propertyID": {
      "@id": "ex:schema-propertyID/schema-identifier-schema-propertyID"
    },
    "schema:value": "NMNH 111312/444",
    "schema:url": "https://iolite-software.com/"
  },
  "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
  "schema:version": "1.0.6",
  "schema:datePublished": "2011-10-20",
  "schema:dateModified": "synthetic schema:dateModified",
  "schema:additionalType": [
    {
      "@id": "ada:EPMAInstrument"
    }
  ],
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "CU routine tephra glass version 1.0 with 6nA",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "ex:schema-propertyID/schema-measurementTechnique-0-schema-identifier-schema-prope"
        },
        "schema:value": "NMNH 111312/444",
        "schema:url": "https://iolite-software.com/"
      },
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques",
      "schema:termCode": "xenon"
    },
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "EPMA-WDS",
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques"
    },
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "LA-ICP-MS",
      "schema:description": "Laser Ablation Inductively Coupled Plasma Mass Spectrometry",
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques"
    }
  ],
  "schema:object": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "CU routine tephra glass version 1.0 with 6nA",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "ex:schema-propertyID/schema-object-0-schema-identifier-schema-propertyID"
        },
        "schema:value": "NMNH 111312/444",
        "schema:url": "https://iolite-software.com/"
      },
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques",
      "schema:termCode": "xenon"
    },
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "silicate glass",
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/materials"
    },
    {
      "@id": "#preparedMount"
    },
    {
      "@id": "#rawAnalyses"
    },
    {
      "@id": "#quantifiedResults"
    },
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "spinel",
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/materials"
    }
  ],
  "schema:instrument": [
    {
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "ESI imageGEO193 laser + Thermo Fischer iCAP Q ICP-MS",
      "schema:hasPart": [
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "Laser Ablation System",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "ESI imageGEO193",
          "schema:description": "193 nm ArF excimer laser ablation system",
          "schema:manufacturer": {
            "@type": [
              "schema:Organization"
            ],
            "schema:name": "Elemental Scientific Lasers (ESI)"
          },
          "@id": "ex:concord-glass-v1-0-6/instrument/instrument/part/Laser-Ablation-System"
        },
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "ICPMS",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "Thermo Fischer iCAP Q",
          "schema:description": "Single-quadrupole ICP-MS",
          "schema:manufacturer": {
            "@type": [
              "schema:Organization"
            ],
            "schema:name": "Thermo Fisher Scientific"
          },
          "@id": "ex:concord-glass-v1-0-6/instrument/instrument/part/ICPMS"
        }
      ],
      "schema:additionalType": [
        {
          "@id": "nxs:base_classes/NXinstrument.html"
        },
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "@id": "ex:concord-glass-v1-0-6/instrument/instrument"
    },
    {
      "@type": [
        "schema:SoftwareApplication"
      ],
      "@id": "ex:SoftwareApplication/schema-instrument-1",
      "schema:name": "CU routine tephra glass version 1.0 with 6nA",
      "schema:version": "1.0.6",
      "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
      "schema:url": "https://iolite-software.com/",
      "ada:toolRole": "acquisition",
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    },
    {
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:name": "Probe for EPMA",
      "schema:version": "9.6.4",
      "ada:toolRole": "acquisition",
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    },
    {
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:name": "Probe for EPMA",
      "schema:version": "9.6.4",
      "ada:toolRole": "dataReduction",
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    },
    {
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:name": "Probe for EPMA",
      "ada:toolRole": "acquisition",
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    },
    {
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:name": "Probe for EPMA",
      "ada:toolRole": "dataReduction",
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    },
    {
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:name": "Iolite",
      "schema:version": "4",
      "schema:url": "https://iolite-software.com/",
      "ada:toolRole": "dataReduction",
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    },
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "@id": "ex:DefinedTerm/schema-instrument-7",
      "schema:name": "CU routine tephra glass version 1.0 with 6nA",
      "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": "Smithsonian catalog",
        "schema:value": "NMNH 111312/444"
      },
      "schema:termCode": "xenon",
      "schema:inDefinedTermSet": {
        "@id": "https://vocab.onegeochemistry.org/epma/beam-damage-methods",
        "schema:name": "CU routine tephra glass version 1.0 with 6nA"
      },
      "ada:reagentRole": "primaryStandard",
      "schema:citation": {
        "@type": [
          "prov:Plan"
        ],
        "schema:name": "CU routine tephra glass version 1.0 with 6nA",
        "schema:url": "https://iolite-software.com/"
      },
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q2356542"
        }
      ]
    },
    {
      "@type": [
        "schema:ChemicalSubstance"
      ],
      "schema:name": "Carbon",
      "ada:reagentRole": "coatingMaterial",
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q2356542"
        }
      ]
    },
    {
      "@type": [
        "schema:ChemicalSubstance"
      ],
      "schema:name": "Albite",
      "ada:reagentRole": "primaryStandard",
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q2356542"
        }
      ]
    },
    {
      "@type": [
        "schema:ChemicalSubstance"
      ],
      "schema:name": "Kaersutite amphibole",
      "ada:reagentRole": "primaryStandard",
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q2356542"
        }
      ]
    },
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "Lipari obsidian ID3506",
      "ada:reagentRole": "secondaryStandard",
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q2356542"
        }
      ]
    },
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "USGS BHVO-2g",
      "ada:reagentRole": "secondaryStandard",
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q2356542"
        }
      ]
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:additionalType": [
      {
        "@id": "https://www.wikidata.org/wiki/Q483242"
      }
    ],
    "schema:name": {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "ex:schema-propertyID/schema-location-schema-name-schema-identifier-schema-propert"
        },
        "schema:value": "NMNH 111312/444",
        "schema:url": "https://iolite-software.com/"
      },
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques",
      "schema:termCode": "xenon",
      "schema:name": "xenon"
    },
    "schema:identifier": {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "ex:schema-propertyID/schema-location-schema-identifier-schema-propertyID"
      },
      "schema:value": "NMNH 111312/444",
      "schema:url": "https://iolite-software.com/"
    },
    "schema:alternateName": [
      "Concord University, Athens, West Virginia, USA"
    ],
    "schema:sameAs": [
      "NMNH 111312/444"
    ],
    "schema:geo": {
      "@type": [
        "schema:GeoCoordinates"
      ],
      "schema:latitude": 15.0,
      "schema:longitude": 15.0
    },
    "geosparql:hasGeometry": {
      "@type": [
        "sf:Point"
      ],
      "geosparql:asWKT": [
        {
          "@type": [
            "geosparql:wktLiteral"
          ],
          "@value": "POINT(-110.9558 32.2319)"
        }
      ],
      "geosparql:crs": {
        "@id": "ex:geosparql-crs/schema-location-geosparql-hasGeometry-geosparql-crs"
      }
    }
  },
  "schema:creator": {
    "@id": "ex:Person/schema-creator",
    "@type": [
      "schema:Person"
    ],
    "schema:name": "CU routine tephra glass version 1.0 with 6nA",
    "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
    "schema:identifier": {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "ex:schema-propertyID/schema-creator-schema-identifier-schema-propertyID"
      },
      "schema:value": "NMNH 111312/444",
      "schema:url": "https://iolite-software.com/"
    },
    "schema:alternateName": [
      "synthetic schema:alternateName"
    ],
    "schema:affiliation": {
      "@id": "ex:Organization/schema-creator-schema-affiliation",
      "@type": [
        "schema:Organization"
      ],
      "schema:additionalType": [
        {
          "@id": "ada:EPMAInstrument"
        },
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "schema:name": "CU routine tephra glass version 1.0 with 6nA",
      "schema:alternateName": [
        "synthetic schema:alternateName"
      ],
      "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "ex:schema-propertyID/schema-creator-schema-affiliation-schema-identifier-schema-p"
        },
        "schema:value": "NMNH 111312/444",
        "schema:url": "https://iolite-software.com/"
      },
      "schema:sameAs": [
        {
          "@id": "ex:schema-sameAs-0/schema-creator-schema-affiliation-schema-sameAs-0"
        }
      ]
    },
    "schema:contactPoint": {
      "@type": [
        "schema:ContactPoint"
      ],
      "schema:email": "metadata@example.org"
    },
    "schema:sameAs": [
      {
        "@id": "ex:schema-sameAs-0/schema-creator-schema-sameAs-0"
      }
    ]
  },
  "schema:actionProcess": {
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "LA-ICP-MS volcanic glass trace element workflow",
    "schema:step": [
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Sample preparation",
        "schema:position": 1,
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:description": "Volcanic glass shards or tephra grains mounted in epoxy, polished to expose flat surfaces, and carbon coated for prior EPMA analysis of major elements (Si used as internal standard).",
        "schema:result": {
          "@id": "#preparedMount"
        }
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "ICP-MS tuning and optimization",
        "schema:position": 2,
        "schema:description": "Tune ICP-MS using auto-tune function on line scan of NIST612. Optimize for maximum sensitivity while minimizing oxide production (ThO/Th ~0.7%).",
        "schema:additionalProperty": [
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "RF Power",
            "schema:valueName": "rfPower",
            "ada:fieldScope": "session",
            "ada:category": "ICP-MS Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": 1200,
            "schema:unitText": "W",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Carrier Gas (He) Flow Rate",
            "schema:valueName": "carrierGasHeFlowRate",
            "ada:fieldScope": "session",
            "ada:category": "ICP-MS Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": 0.9,
            "schema:unitText": "L/min",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Carrier Gas (Ar) Flow Rate",
            "schema:valueName": "carrierGasArFlowRate",
            "ada:fieldScope": "session",
            "ada:category": "ICP-MS Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": 0.8,
            "schema:unitText": "L/min",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Signal Smoothing",
            "schema:valueName": "signalSmoothing",
            "ada:fieldScope": "method",
            "ada:category": "ICP-MS Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": true,
            "schema:valueRequired": false,
            "schema:defaultValue": "Glass smoothing device",
            "ada:tier": "R"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Oxide Production (ThO/Th)",
            "schema:valueName": "oxideProduction",
            "ada:fieldScope": "session",
            "ada:category": "ICP-MS Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": "ca. 0.7%",
            "ada:tier": "M"
          }
        ]
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Laser ablation calibration",
        "schema:position": 3,
        "schema:description": "Calibrate using NIST612 as primary reference material. Verify with secondary standards NIST610, ATHO-G, and StHs6/80-G.",
        "schema:instrument": [
          {
            "@type": [
              "schema:DefinedTerm"
            ],
            "schema:name": "NIST SRM 612",
            "schema:description": "Trace Elements in Glass (nominal 50 ppm)",
            "ada:reagentRole": "primaryStandard",
            "schema:citation": "Jochum et al. (2011), Geostandards and Geoanalytical Research, 35(4): 397â€“429.",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:DefinedTerm"
            ],
            "schema:name": "NIST SRM 610",
            "schema:description": "Trace Elements in Glass (nominal 500 ppm)",
            "ada:reagentRole": "secondaryStandard",
            "schema:citation": "Jochum et al. (2011), Geostandards and Geoanalytical Research, 35(4): 397â€“429.",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:DefinedTerm"
            ],
            "schema:name": "ATHO-G",
            "schema:description": "MPI-DING Icelandic rhyolite glass",
            "ada:reagentRole": "secondaryStandard",
            "schema:citation": "Jochum et al. (2006), Geochemistry Geophysics Geosystems, 7(2).",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:DefinedTerm"
            ],
            "schema:name": "StHs6/80-G",
            "schema:description": "MPI-DING St. Helens dacite glass",
            "ada:reagentRole": "secondaryStandard",
            "schema:citation": "Jochum et al. (2006), Geochemistry Geophysics Geosystems, 7(2).",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          }
        ]
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Laser ablation data acquisition",
        "schema:position": 4,
        "schema:description": "Ablate sample in point mode with 15â€“20 um spot. 30 s gas blank followed by 40 s ablation. Helium carrier gas transports aerosol to ICP-MS via signal smoothing device.",
        "schema:object": {
          "@id": "#preparedMount"
        },
        "schema:additionalProperty": [
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Laser Wavelength",
            "schema:valueName": "laserWavelength",
            "ada:fieldScope": "method",
            "ada:category": "Laser Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": true,
            "schema:valueRequired": true,
            "schema:defaultValue": "193 nm (ArF excimer)",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Laser Spot Width",
            "schema:valueName": "laserSpotWidth",
            "ada:fieldScope": "session",
            "ada:category": "Laser Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": "15; 20",
            "schema:description": "Spot width in um; multiple values if varied during session.",
            "schema:unitText": "um",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Laser Spot Path Geometry",
            "schema:valueName": "laserSpotPathGeometry",
            "schema:inDefinedTermSet": {
              "@id": "https://vocab.onegeochemistry.org/laicpms/spot-geometries"
            },
            "ada:fieldScope": "session",
            "ada:category": "Laser Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": "point",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Laser Energy",
            "schema:valueName": "laserEnergy",
            "ada:fieldScope": "session",
            "ada:category": "Laser Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": 0.001,
            "schema:unitText": "mJ",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Laser Pulse Time",
            "schema:valueName": "laserPulseTime",
            "ada:fieldScope": "method",
            "ada:category": "Laser Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": true,
            "schema:valueRequired": true,
            "schema:defaultValue": "7 ns",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Repetition Rate",
            "schema:valueName": "repetitionRate",
            "ada:fieldScope": "session",
            "ada:category": "Laser Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": 5,
            "schema:unitText": "Hz",
            "ada:tier": "M"
          }
        ],
        "schema:result": {
          "@id": "#rawSignals"
        }
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:position": 5,
        "schema:description": "Process raw time-resolved signals in Iolite 4. Background subtraction using 30 s pre-ablation gas blank. Normalize to NIST612 with Si as internal standard. Calculate concentrations and sample-individual detection limits per Pettke et al. (2012).",
        "schema:object": {
          "@id": "#rawSignals"
        },
        "schema:result": {
          "@id": "#quantifiedConcentrations"
        },
        "schema:instrument": [
          {
            "@type": [
              "schema:SoftwareApplication"
            ],
            "schema:name": "Iolite",
            "schema:version": "4",
            "ada:toolRole": "dataReduction",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q7397"
              }
            ]
          }
        ]
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Quality control",
        "schema:position": 6,
        "schema:description": "Secondary standards (NIST610, ATHO-G, StHs6/80-G) analysed interspersed with unknowns in ratio 2 calibration / 4 QC / 15 unknowns. Drift monitored via repeated NIST612 analyses throughout session.",
        "schema:object": {
          "@id": "#quantifiedConcentrations"
        },
        "dqv:hasQualityMeasurement": [
          {
            "@type": [
              "dqv:QualityMeasurement"
            ],
            "dqv:isMeasurementOf": "oxide production",
            "dqv:value": "ThO/Th ca. 0.7%"
          },
          {
            "@type": [
              "dqv:QualityMeasurement"
            ],
            "dqv:isMeasurementOf": "detection limit method",
            "dqv:value": "Sample-individual LOD per Pettke et al. (2012)"
          }
        ]
      }
    ]
  },
  "schema:additionalProperty": [
    {
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:name": "CU routine tephra glass version 1.0 with 6nA",
      "schema:valueName": "additionalNotes",
      "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
      "schema:propertyID": [
        {
          "@type": [
            "schema:DefinedTerm"
          ],
          "schema:name": "CU routine tephra glass version 1.0 with 6nA",
          "schema:identifier": {
            "@type": [
              "schema:PropertyValue"
            ],
            "schema:value": "NMNH 111312/444",
            "schema:url": "https://iolite-software.com/"
          },
          "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques",
          "schema:termCode": "xenon"
        }
      ],
      "schema:inDefinedTermSet": {
        "@type": [
          "schema:CreativeWork"
        ],
        "schema:name": "CU routine tephra glass version 1.0 with 6nA",
        "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
        "schema:url": "https://iolite-software.com/"
      },
      "schema:defaultValue": "Water by difference included in x-ray matrix corrections for improved accuracy on hydrated glasses; offline multi-standard blank correction; offline standards-based normalization",
      "schema:readonlyValue": true,
      "schema:valueRequired": false,
      "schema:minValue": 1,
      "schema:maxValue": 200,
      "schema:stepValue": 15.0,
      "schema:valuePattern": "synthetic schema:valuePattern",
      "schema:multipleValues": true,
      "ada:fieldScope": "method",
      "ada:category": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "CU routine tephra glass version 1.0 with 6nA",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "ex:schema-propertyID/schema-additionalProperty-0-ada-category-schema-identifier-s"
          },
          "schema:value": "NMNH 111312/444",
          "schema:url": "https://iolite-software.com/"
        },
        "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques",
        "schema:termCode": "xenon"
      },
      "ada:dataType": "string",
      "schema:unitText": "kV",
      "schema:unitCode": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "CU routine tephra glass version 1.0 with 6nA",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "ex:schema-propertyID/schema-additionalProperty-0-schema-unitCode-schema-identifie"
          },
          "schema:value": "NMNH 111312/444",
          "schema:url": "https://iolite-software.com/"
        },
        "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques",
        "schema:termCode": "xenon"
      },
      "ada:cdifPropertyPath": "#/schema:variableMeasured/schema:name",
      "ada:tier": "M"
    },
    {
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:name": "Accelerating Voltage",
      "schema:valueName": "acceleratingVoltage",
      "ada:fieldScope": "method",
      "ada:category": "Beam Conditions",
      "ada:dataType": "number",
      "schema:readonlyValue": true,
      "schema:valueRequired": true,
      "schema:defaultValue": 15,
      "schema:unitText": "kV",
      "ada:tier": "M"
    },
    {
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:name": "Beam Current",
      "schema:valueName": "beamCurrent",
      "ada:fieldScope": "method",
      "ada:category": "Beam Conditions",
      "ada:dataType": "number",
      "schema:readonlyValue": true,
      "schema:valueRequired": true,
      "schema:defaultValue": 6,
      "schema:minValue": 1,
      "schema:maxValue": 200,
      "schema:unitText": "nA",
      "ada:tier": "M"
    },
    {
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:name": "Beam Diameter",
      "schema:valueName": "beamDiameter",
      "ada:fieldScope": "session",
      "ada:category": "Beam Conditions",
      "ada:dataType": "number",
      "schema:readonlyValue": false,
      "schema:valueRequired": true,
      "schema:defaultValue": 10,
      "schema:minValue": 0,
      "schema:maxValue": 50,
      "schema:unitText": "um",
      "ada:tier": "M"
    },
    {
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:name": "Beam Damage Minimization",
      "schema:valueName": "beamDamageMinimization",
      "schema:inDefinedTermSet": {
        "@id": "https://vocab.onegeochemistry.org/epma/beam-damage-methods"
      },
      "ada:fieldScope": "method",
      "ada:category": "Beam Conditions",
      "ada:dataType": "string",
      "schema:readonlyValue": true,
      "schema:valueRequired": false,
      "schema:defaultValue": "Si, Al, Na acquired first; 6-7 time intervals for TDI correction",
      "ada:tier": "R"
    },
    {
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:name": "Matrix Correction Model",
      "schema:valueName": "matrixCorrectionModel",
      "schema:propertyID": [
        {
          "@id": "https://vocab.onegeochemistry.org/epma/matrix-correction"
        }
      ],
      "schema:inDefinedTermSet": {
        "@id": "https://vocab.onegeochemistry.org/epma/matrix-correction-models"
      },
      "ada:fieldScope": "method",
      "ada:category": "Data Processing",
      "ada:dataType": "string",
      "schema:readonlyValue": true,
      "schema:valueRequired": true,
      "schema:defaultValue": "Armstrong/Packwood-Brown 1981 MAS Phi(pz) with CITZMU MACs",
      "ada:tier": "M"
    }
  ],
  "ada:targetSpeciesTemplate": {
    "ada:targetSpeciesColumns": [
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "CU routine tephra glass version 1.0 with 6nA",
        "schema:valueName": "targetSpecies",
        "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
        "schema:propertyID": [
          {
            "@type": [
              "schema:DefinedTerm"
            ],
            "schema:name": "CU routine tephra glass version 1.0 with 6nA",
            "schema:identifier": {
              "@type": [
                "schema:PropertyValue"
              ],
              "schema:value": "NMNH 111312/444",
              "schema:url": "https://iolite-software.com/"
            },
            "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques",
            "schema:termCode": "xenon"
          }
        ],
        "schema:inDefinedTermSet": {
          "@type": [
            "schema:CreativeWork"
          ],
          "schema:name": "CU routine tephra glass version 1.0 with 6nA",
          "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
          "schema:url": "https://iolite-software.com/"
        },
        "schema:defaultValue": "Water by difference included in x-ray matrix corrections for improved accuracy on hydrated glasses; offline multi-standard blank correction; offline standards-based normalization",
        "schema:readonlyValue": true,
        "schema:valueRequired": true,
        "schema:minValue": 1,
        "schema:maxValue": 200,
        "schema:valuePattern": "synthetic schema:valuePattern",
        "ada:dataType": "string",
        "schema:unitText": "kV",
        "ada:tier": "M",
        "ada:cdifPropertyPath": "#/schema:variableMeasured/schema:name"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Beam Current (nA)",
        "schema:valueName": "beamCurrent",
        "ada:dataType": "number",
        "schema:valueRequired": true,
        "schema:minValue": 1,
        "schema:maxValue": 200,
        "schema:unitText": "nA",
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Spectrometer",
        "schema:valueName": "spectrometer",
        "ada:dataType": "string",
        "schema:valueRequired": false,
        "ada:tier": "R"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Sequence",
        "schema:valueName": "sequence",
        "ada:dataType": "integer",
        "schema:valueRequired": false,
        "ada:tier": "R"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Diffracting Crystal",
        "schema:valueName": "diffractingCrystal",
        "schema:inDefinedTermSet": {
          "@id": "https://vocab.onegeochemistry.org/epma/diffracting-crystals"
        },
        "ada:dataType": "string",
        "schema:valueRequired": true,
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Detector Type",
        "schema:valueName": "detectorType",
        "ada:dataType": "string",
        "schema:valueRequired": false,
        "ada:tier": "R",
        "schema:inDefinedTermSet": {
          "@type": "schema:DefinedTermSet",
          "schema:hasDefinedTerm": [
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "xenon",
              "schema:name": "xenon"
            },
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "P-10",
              "schema:name": "P-10"
            },
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "SDD",
              "schema:name": "SDD"
            },
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "Si(Li)",
              "schema:name": "Si(Li)"
            },
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "Other",
              "schema:name": "Other"
            }
          ],
          "schema:name": "Detector Type vocabulary"
        }
      }
    ],
    "ada:defaultTargetSpecies": [
      "SiO2",
      {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "TiO2",
        "schema:termCode": "TiO2",
        "schema:inDefinedTermSet": "https://w3id.org/ada/vocab/analyte"
      },
      {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "Al2O3",
        "schema:termCode": "Al2O3",
        "schema:inDefinedTermSet": "https://w3id.org/ada/vocab/analyte"
      },
      {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "Cr2O3",
        "schema:termCode": "Cr2O3",
        "schema:inDefinedTermSet": "https://w3id.org/ada/vocab/analyte"
      }
    ]
  },
  "ada:monitoredPropertyTemplate": {
    "ada:monitoredPropertyColumns": [
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "CU routine tephra glass version 1.0 with 6nA",
        "schema:valueName": "monitoredProperty",
        "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
        "schema:propertyID": [
          {
            "@type": [
              "schema:DefinedTerm"
            ],
            "schema:name": "CU routine tephra glass version 1.0 with 6nA",
            "schema:identifier": {
              "@type": [
                "schema:PropertyValue"
              ],
              "schema:value": "NMNH 111312/444",
              "schema:url": "https://iolite-software.com/"
            },
            "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques",
            "schema:termCode": "xenon"
          }
        ],
        "schema:inDefinedTermSet": {
          "@type": [
            "schema:CreativeWork"
          ],
          "schema:name": "CU routine tephra glass version 1.0 with 6nA",
          "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
          "schema:url": "https://iolite-software.com/"
        },
        "schema:defaultValue": "Water by difference included in x-ray matrix corrections for improved accuracy on hydrated glasses; offline multi-standard blank correction; offline standards-based normalization",
        "schema:readonlyValue": true,
        "schema:valueRequired": true,
        "schema:minValue": 1,
        "schema:maxValue": 200,
        "schema:valuePattern": "synthetic schema:valuePattern",
        "ada:dataType": "string",
        "schema:unitText": "kV",
        "ada:tier": "M",
        "ada:cdifPropertyPath": "#/schema:variableMeasured/schema:name"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Monitored Property Role",
        "schema:valueName": "monitoredPropertyRole",
        "schema:description": "Why this property is monitored: Target | Interference monitor | Internal standard | Phase monitor | Mass-bias monitor. Several values where one monitored property serves more than one purpose. amds-ldeo/tapp#23.",
        "ada:dataType": "string",
        "schema:readonlyValue": true
      }
    ],
    "ada:defaultMonitoredProperties": [
      {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "CU routine tephra glass version 1.0 with 6nA",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "ex:schema-propertyID/ada-monitoredPropertyTemplate-ada-defaultMonitoredProperties"
          },
          "schema:value": "NMNH 111312/444",
          "schema:url": "https://iolite-software.com/"
        },
        "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques",
        "schema:termCode": "xenon"
      },
      {
        "monitoredProperty": "⁵⁶Fe",
        "targetSpecies": "Fe",
        "monitoredPropertyRole": [
          "Target",
          "Internal standard"
        ]
      }
    ]
  },
  "ada:reportedPropertyTemplate": {
    "ada:reportedPropertyColumns": [
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "CU routine tephra glass version 1.0 with 6nA",
        "schema:valueName": "reportedProperty",
        "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
        "schema:propertyID": [
          {
            "@type": [
              "schema:DefinedTerm"
            ],
            "schema:name": "CU routine tephra glass version 1.0 with 6nA",
            "schema:identifier": {
              "@type": [
                "schema:PropertyValue"
              ],
              "schema:value": "NMNH 111312/444",
              "schema:url": "https://iolite-software.com/"
            },
            "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques",
            "schema:termCode": "xenon"
          }
        ],
        "schema:inDefinedTermSet": {
          "@type": [
            "schema:CreativeWork"
          ],
          "schema:name": "CU routine tephra glass version 1.0 with 6nA",
          "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
          "schema:url": "https://iolite-software.com/"
        },
        "schema:defaultValue": "Water by difference included in x-ray matrix corrections for improved accuracy on hydrated glasses; offline multi-standard blank correction; offline standards-based normalization",
        "schema:readonlyValue": true,
        "schema:valueRequired": true,
        "schema:minValue": 1,
        "schema:maxValue": 200,
        "schema:valuePattern": "synthetic schema:valuePattern",
        "ada:dataType": "string",
        "schema:unitText": "kV",
        "ada:tier": "M",
        "ada:cdifPropertyPath": "#/schema:variableMeasured/schema:name"
      }
    ],
    "ada:defaultReportedProperties": [
      {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "CU routine tephra glass version 1.0 with 6nA",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "ex:schema-propertyID/ada-reportedPropertyTemplate-ada-defaultReportedProperties-0"
          },
          "schema:value": "NMNH 111312/444",
          "schema:url": "https://iolite-software.com/"
        },
        "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques",
        "schema:termCode": "xenon"
      }
    ]
  },
  "ada:standardTemplate": {
    "ada:standardColumns": [
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Reference Material",
        "schema:valueName": "standard",
        "schema:description": "The standard named in this row. One row per standard; what each one calibrates is the assignment table, which is not built yet (tapp#22).",
        "ada:dataType": "string",
        "schema:readonlyValue": true,
        "schema:valueRequired": true,
        "ada:tier": "M",
        "ada:cdifPropertyPath": "#/schema:variableMeasured/schema:name"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Reference Material Type",
        "schema:valueName": "referenceMaterialType",
        "schema:description": "The standard's OWN material -- its matrix, not a target material of the procedure.",
        "ada:dataType": "string",
        "ada:tier": "R"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Reference Material Identifier",
        "schema:valueName": "referenceMaterialIdentifier",
        "schema:description": "Registered identifier for the specific material, where one exists.",
        "ada:dataType": "string",
        "ada:tier": "R"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Reference Value Source",
        "schema:valueName": "referenceValueSource",
        "schema:description": "Citation for the accepted values used for this standard.",
        "ada:dataType": "string",
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Reference Value",
        "schema:valueName": "referenceValue",
        "schema:description": "The accepted value itself, for the reported property this row is about. Delivered in tapp 2a96259. NOT populated on the rows below, for two reasons recorded in this template's description: the workbook types it \"Numeric + unit\" and a row is a flat object of scalar cells, so there is nowhere per-cell to state the unit (asked for as amds-ldeo/tapp#25); and the rows here are one per standard rather than one per (standard, reported property) pair, because no reportedProperty key column is declared yet.",
        "ada:dataType": "number",
        "ada:tier": "R"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Reference Value Uncertainty",
        "schema:valueName": "referenceValueUncertainty",
        "schema:description": "The uncertainty on the accepted value. Same two reasons as referenceValue: no per-cell unit (amds-ldeo/tapp#25) and no reportedProperty key column yet.",
        "ada:dataType": "number",
        "ada:tier": "R"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Reference Value Uncertainty Basis",
        "schema:valueName": "referenceValueUncertaintyBasis",
        "schema:description": "What the uncertainty means -- 1s, 2s, 2SE, a 95% confidence interval, or expanded with k=2. Unitless, so this one is complete as it stands.",
        "ada:dataType": "string",
        "ada:tier": "R"
      }
    ],
    "ada:defaultStandards": [
      {
        "standard": "CU routine tephra glass version 1.0 with 6nA",
        "referenceMaterialType": "rhyolitic glass",
        "referenceMaterialIdentifier": "in-house, unregistered",
        "referenceValueSource": "in-house characterization, this laboratory"
      },
      {
        "standard": "Albite",
        "referenceMaterialType": "albite (plagioclase feldspar)",
        "referenceMaterialIdentifier": "in-house, unregistered",
        "referenceValueSource": "in-house characterization, this laboratory"
      },
      {
        "standard": "Kaersutite amphibole",
        "referenceMaterialType": "kaersutite amphibole",
        "referenceMaterialIdentifier": "NMNH 143965",
        "referenceValueSource": "Jarosewich, Nelen & Norberg 1980, Geostandards Newsletter 4, 43-47"
      },
      {
        "standard": "Lipari obsidian ID3506",
        "referenceMaterialType": "rhyolitic obsidian glass",
        "referenceMaterialIdentifier": "ID3506",
        "referenceValueSource": "Hunt & Hill 1996, Quaternary International 34-36, 229-241"
      },
      {
        "standard": "USGS BHVO-2g",
        "referenceMaterialType": "basaltic glass",
        "referenceMaterialIdentifier": "USGS BHVO-2G",
        "referenceValueSource": "Jochum et al. 2005, Geostandards and Geoanalytical Research 29, 285-302"
      }
    ]
  },
  "dqv:hasQualityMeasurement": [
    {
      "@type": [
        "dqv:QualityMeasurement"
      ],
      "dqv:isMeasurementOf": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "CU routine tephra glass version 1.0 with 6nA",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "ex:schema-propertyID/dqv-hasQualityMeasurement-0-dqv-isMeasurementOf-schema-ident"
          },
          "schema:value": "NMNH 111312/444",
          "schema:url": "https://iolite-software.com/"
        },
        "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques",
        "schema:termCode": "xenon"
      },
      "dqv:value": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "CU routine tephra glass version 1.0 with 6nA",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "ex:schema-propertyID/dqv-hasQualityMeasurement-0-dqv-value-schema-identifier-sche"
          },
          "schema:value": "NMNH 111312/444",
          "schema:url": "https://iolite-software.com/"
        },
        "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques",
        "schema:termCode": "xenon"
      }
    },
    {
      "@type": [
        "dqv:QualityMeasurement"
      ],
      "dqv:isMeasurementOf": "analytical precision (1-sigma)",
      "dqv:value": "Reported per element on secondary standards; see relatedLink publications"
    },
    {
      "@type": [
        "dqv:QualityMeasurement"
      ],
      "dqv:isMeasurementOf": "analytical reproducibility",
      "dqv:value": "Davis et al. (2017) report reproducibility on spinels PS211, PS212, OC231350, KLB8304"
    },
    {
      "@type": [
        "dqv:QualityMeasurement"
      ],
      "dqv:isMeasurementOf": "oxide production",
      "dqv:value": "ThO/Th ca. 0.7%"
    },
    {
      "@type": [
        "dqv:QualityMeasurement"
      ],
      "dqv:isMeasurementOf": "detection limit method",
      "dqv:value": "Sample-individual LOD per Pettke et al. (2012)"
    }
  ],
  "schema:relatedLink": [
    {
      "@type": [
        "schema:CreativeWork"
      ],
      "schema:name": "CU routine tephra glass version 1.0 with 6nA",
      "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
      "schema:url": "https://iolite-software.com/"
    }
  ],
  "schema:funding": [
    {
      "@id": "ex:MonetaryGrant/schema-funding-0",
      "@type": [
        "schema:MonetaryGrant"
      ],
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "ex:schema-propertyID/schema-funding-0-schema-identifier-schema-propertyID"
        },
        "schema:value": "NMNH 111312/444",
        "schema:url": "https://iolite-software.com/"
      },
      "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
      "schema:name": "CU routine tephra glass version 1.0 with 6nA",
      "schema:funder": {
        "@id": "ex:Organization/schema-funding-0-schema-funder",
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "Deutsche Forschungsgemeinschaft (DFG)",
        "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "ex:schema-propertyID/schema-funding-0-schema-funder-schema-identifier-schema-prop"
          },
          "schema:value": "NMNH 111312/444",
          "schema:url": "https://iolite-software.com/"
        },
        "schema:alternateName": [
          "synthetic schema:alternateName"
        ],
        "schema:affiliation": {
          "@id": "ex:Organization/schema-funding-0-schema-funder-schema-affiliation",
          "@type": [
            "schema:Organization"
          ],
          "schema:additionalType": [
            {
              "@id": "ada:EPMAInstrument"
            },
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "CU routine tephra glass version 1.0 with 6nA",
          "schema:alternateName": [
            "synthetic schema:alternateName"
          ],
          "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
          "schema:identifier": {
            "@type": [
              "schema:PropertyValue"
            ],
            "schema:propertyID": "synthetic schema:propertyID",
            "schema:value": "NMNH 111312/444",
            "schema:url": "https://iolite-software.com/"
          },
          "schema:sameAs": [
            {
              "@id": "ex:schema-sameAs-0/schema-funding-0-schema-funder-schema-affiliation-schema-sam"
            }
          ]
        },
        "schema:contactPoint": {
          "@type": [
            "schema:ContactPoint"
          ],
          "schema:email": "metadata@example.org"
        },
        "schema:sameAs": [
          {
            "@id": "ex:schema-sameAs-0/schema-funding-0-schema-funder-schema-sameAs-0"
          }
        ]
      }
    },
    {
      "@type": [
        "schema:MonetaryGrant"
      ],
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:value": "DFG INST 216/1019-1 FUGG no. 665508"
      },
      "schema:funder": {
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "Deutsche Forschungsgemeinschaft (DFG)"
      }
    }
  ],
  "schema:variableMeasured": [
    {
      "@type": [
        "prov:Plan"
      ],
      "schema:name": "CU routine tephra glass version 1.0 with 6nA",
      "ada:dataType": "string",
      "schema:defaultValue": "Water by difference included in x-ray matrix corrections for improved accuracy on hydrated glasses; offline multi-standard blank correction; offline standards-based normalization",
      "schema:value": "NMNH 111312/444"
    }
  ],
  "ada:calibrationAssignmentTemplate": {
    "ada:calibrationAssignmentColumns": [
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Target Material",
        "schema:valueName": "targetMaterial",
        "schema:description": "First half of the row key: the material the assignment applies to. Reused from the target-material table, so a row joins to it on the name that table already uses.",
        "ada:dataType": "string",
        "schema:readonlyValue": true,
        "schema:valueRequired": true,
        "ada:tier": "M",
        "ada:cdifPropertyPath": "#/schema:variableMeasured/schema:name"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Target Species",
        "schema:valueName": "targetSpecies",
        "schema:description": "Second half of the row key. Without it a row names no assignment: 'olivine' alone does not say which species.",
        "ada:dataType": "string",
        "schema:readonlyValue": true,
        "schema:valueRequired": true,
        "ada:tier": "M",
        "ada:cdifPropertyPath": "#/schema:variableMeasured/schema:name"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Calibration Standard",
        "schema:valueName": "calibrationStandard",
        "schema:description": "The primary-calibration role. The role IS this column's identity, not a value in a role column -- so a standard serving as primary for one phase and secondary for another is two rows differing in which column is filled.",
        "ada:dataType": "string",
        "ada:tier": "R"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Quality-Control Standards",
        "schema:valueName": "qualityControlStandards",
        "schema:description": "The secondary (quality-control) role. Values name entries in ada:defaultStandards; the standard's own facts stay in the standards table.",
        "ada:dataType": "string",
        "ada:tier": "R"
      }
    ],
    "ada:defaultCalibrationAssignments": [
      {
        "targetMaterial": "olivine",
        "targetSpecies": "Mg",
        "calibrationStandard": "USNM San Carlos olivine 111312",
        "qualityControlStandards": "Springwater olivine"
      },
      {
        "targetMaterial": "olivine",
        "targetSpecies": "Fe",
        "calibrationStandard": "USNM San Carlos olivine 111312",
        "qualityControlStandards": "Springwater olivine"
      },
      {
        "targetMaterial": "kaersutite amphibole",
        "targetSpecies": "Si",
        "calibrationStandard": "Kaersutite amphibole",
        "qualityControlStandards": "Lipari obsidian ID3506"
      }
    ]
  }
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "ada": "https://ada.astromat.org/metadata/",
      "schema": "http://schema.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "dqv": "http://www.w3.org/ns/dqv#",
      "prov": "http://www.w3.org/ns/prov#"
    },
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/tappDefinition/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ada": "https://ada.astromat.org/metadata/",
      "ex": "https://example.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "dqv": "http://www.w3.org/ns/dqv#",
      "prov": "http://www.w3.org/ns/prov#",
      "skos": "http://www.w3.org/2004/02/skos/core#",
      "nxs": "https://manual.nexusformat.org/classes/"
    }
  ],
  "@id": "https://registry.onegeochemistry.org/methods/concord-glass-v1-0-6",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "CU routine tephra glass version 1.0 with 6nA",
  "schema:identifier": {
    "@type": [
      "schema:PropertyValue"
    ],
    "schema:propertyID": {
      "@id": "ex:schema-propertyID/schema-identifier-schema-propertyID"
    },
    "schema:value": "NMNH 111312/444",
    "schema:url": "https://iolite-software.com/"
  },
  "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
  "schema:version": "1.0.6",
  "schema:datePublished": "2011-10-20",
  "schema:dateModified": "synthetic schema:dateModified",
  "schema:additionalType": [
    {
      "@id": "ada:EPMAInstrument"
    }
  ],
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "CU routine tephra glass version 1.0 with 6nA",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "ex:schema-propertyID/schema-measurementTechnique-0-schema-identifier-schema-prope"
        },
        "schema:value": "NMNH 111312/444",
        "schema:url": "https://iolite-software.com/"
      },
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques",
      "schema:termCode": "xenon"
    },
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "EPMA-WDS",
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques"
    },
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "LA-ICP-MS",
      "schema:description": "Laser Ablation Inductively Coupled Plasma Mass Spectrometry",
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques"
    }
  ],
  "schema:object": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "CU routine tephra glass version 1.0 with 6nA",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "ex:schema-propertyID/schema-object-0-schema-identifier-schema-propertyID"
        },
        "schema:value": "NMNH 111312/444",
        "schema:url": "https://iolite-software.com/"
      },
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques",
      "schema:termCode": "xenon"
    },
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "silicate glass",
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/materials"
    },
    {
      "@id": "#preparedMount"
    },
    {
      "@id": "#rawAnalyses"
    },
    {
      "@id": "#quantifiedResults"
    },
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "spinel",
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/materials"
    }
  ],
  "schema:instrument": [
    {
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "ESI imageGEO193 laser + Thermo Fischer iCAP Q ICP-MS",
      "schema:hasPart": [
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "Laser Ablation System",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "ESI imageGEO193",
          "schema:description": "193 nm ArF excimer laser ablation system",
          "schema:manufacturer": {
            "@type": [
              "schema:Organization"
            ],
            "schema:name": "Elemental Scientific Lasers (ESI)"
          },
          "@id": "ex:concord-glass-v1-0-6/instrument/instrument/part/Laser-Ablation-System"
        },
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "ICPMS",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "Thermo Fischer iCAP Q",
          "schema:description": "Single-quadrupole ICP-MS",
          "schema:manufacturer": {
            "@type": [
              "schema:Organization"
            ],
            "schema:name": "Thermo Fisher Scientific"
          },
          "@id": "ex:concord-glass-v1-0-6/instrument/instrument/part/ICPMS"
        }
      ],
      "schema:additionalType": [
        {
          "@id": "nxs:base_classes/NXinstrument.html"
        },
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "@id": "ex:concord-glass-v1-0-6/instrument/instrument"
    },
    {
      "@type": [
        "schema:SoftwareApplication"
      ],
      "@id": "ex:SoftwareApplication/schema-instrument-1",
      "schema:name": "CU routine tephra glass version 1.0 with 6nA",
      "schema:version": "1.0.6",
      "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
      "schema:url": "https://iolite-software.com/",
      "ada:toolRole": "acquisition",
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    },
    {
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:name": "Probe for EPMA",
      "schema:version": "9.6.4",
      "ada:toolRole": "acquisition",
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    },
    {
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:name": "Probe for EPMA",
      "schema:version": "9.6.4",
      "ada:toolRole": "dataReduction",
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    },
    {
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:name": "Probe for EPMA",
      "ada:toolRole": "acquisition",
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    },
    {
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:name": "Probe for EPMA",
      "ada:toolRole": "dataReduction",
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    },
    {
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:name": "Iolite",
      "schema:version": "4",
      "schema:url": "https://iolite-software.com/",
      "ada:toolRole": "dataReduction",
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    },
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "@id": "ex:DefinedTerm/schema-instrument-7",
      "schema:name": "CU routine tephra glass version 1.0 with 6nA",
      "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": "Smithsonian catalog",
        "schema:value": "NMNH 111312/444"
      },
      "schema:termCode": "xenon",
      "schema:inDefinedTermSet": {
        "@id": "https://vocab.onegeochemistry.org/epma/beam-damage-methods",
        "schema:name": "CU routine tephra glass version 1.0 with 6nA"
      },
      "ada:reagentRole": "primaryStandard",
      "schema:citation": {
        "@type": [
          "prov:Plan"
        ],
        "schema:name": "CU routine tephra glass version 1.0 with 6nA",
        "schema:url": "https://iolite-software.com/"
      },
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q2356542"
        }
      ]
    },
    {
      "@type": [
        "schema:ChemicalSubstance"
      ],
      "schema:name": "Carbon",
      "ada:reagentRole": "coatingMaterial",
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q2356542"
        }
      ]
    },
    {
      "@type": [
        "schema:ChemicalSubstance"
      ],
      "schema:name": "Albite",
      "ada:reagentRole": "primaryStandard",
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q2356542"
        }
      ]
    },
    {
      "@type": [
        "schema:ChemicalSubstance"
      ],
      "schema:name": "Kaersutite amphibole",
      "ada:reagentRole": "primaryStandard",
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q2356542"
        }
      ]
    },
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "Lipari obsidian ID3506",
      "ada:reagentRole": "secondaryStandard",
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q2356542"
        }
      ]
    },
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "USGS BHVO-2g",
      "ada:reagentRole": "secondaryStandard",
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q2356542"
        }
      ]
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:additionalType": [
      {
        "@id": "https://www.wikidata.org/wiki/Q483242"
      }
    ],
    "schema:name": {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "ex:schema-propertyID/schema-location-schema-name-schema-identifier-schema-propert"
        },
        "schema:value": "NMNH 111312/444",
        "schema:url": "https://iolite-software.com/"
      },
      "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques",
      "schema:termCode": "xenon",
      "schema:name": "xenon"
    },
    "schema:identifier": {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "ex:schema-propertyID/schema-location-schema-identifier-schema-propertyID"
      },
      "schema:value": "NMNH 111312/444",
      "schema:url": "https://iolite-software.com/"
    },
    "schema:alternateName": [
      "Concord University, Athens, West Virginia, USA"
    ],
    "schema:sameAs": [
      "NMNH 111312/444"
    ],
    "schema:geo": {
      "@type": [
        "schema:GeoCoordinates"
      ],
      "schema:latitude": 15.0,
      "schema:longitude": 15.0
    },
    "geosparql:hasGeometry": {
      "@type": [
        "sf:Point"
      ],
      "geosparql:asWKT": [
        {
          "@type": [
            "geosparql:wktLiteral"
          ],
          "@value": "POINT(-110.9558 32.2319)"
        }
      ],
      "geosparql:crs": {
        "@id": "ex:geosparql-crs/schema-location-geosparql-hasGeometry-geosparql-crs"
      }
    }
  },
  "schema:creator": {
    "@id": "ex:Person/schema-creator",
    "@type": [
      "schema:Person"
    ],
    "schema:name": "CU routine tephra glass version 1.0 with 6nA",
    "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
    "schema:identifier": {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "ex:schema-propertyID/schema-creator-schema-identifier-schema-propertyID"
      },
      "schema:value": "NMNH 111312/444",
      "schema:url": "https://iolite-software.com/"
    },
    "schema:alternateName": [
      "synthetic schema:alternateName"
    ],
    "schema:affiliation": {
      "@id": "ex:Organization/schema-creator-schema-affiliation",
      "@type": [
        "schema:Organization"
      ],
      "schema:additionalType": [
        {
          "@id": "ada:EPMAInstrument"
        },
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "schema:name": "CU routine tephra glass version 1.0 with 6nA",
      "schema:alternateName": [
        "synthetic schema:alternateName"
      ],
      "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "ex:schema-propertyID/schema-creator-schema-affiliation-schema-identifier-schema-p"
        },
        "schema:value": "NMNH 111312/444",
        "schema:url": "https://iolite-software.com/"
      },
      "schema:sameAs": [
        {
          "@id": "ex:schema-sameAs-0/schema-creator-schema-affiliation-schema-sameAs-0"
        }
      ]
    },
    "schema:contactPoint": {
      "@type": [
        "schema:ContactPoint"
      ],
      "schema:email": "metadata@example.org"
    },
    "schema:sameAs": [
      {
        "@id": "ex:schema-sameAs-0/schema-creator-schema-sameAs-0"
      }
    ]
  },
  "schema:actionProcess": {
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "LA-ICP-MS volcanic glass trace element workflow",
    "schema:step": [
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Sample preparation",
        "schema:position": 1,
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:description": "Volcanic glass shards or tephra grains mounted in epoxy, polished to expose flat surfaces, and carbon coated for prior EPMA analysis of major elements (Si used as internal standard).",
        "schema:result": {
          "@id": "#preparedMount"
        }
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "ICP-MS tuning and optimization",
        "schema:position": 2,
        "schema:description": "Tune ICP-MS using auto-tune function on line scan of NIST612. Optimize for maximum sensitivity while minimizing oxide production (ThO/Th ~0.7%).",
        "schema:additionalProperty": [
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "RF Power",
            "schema:valueName": "rfPower",
            "ada:fieldScope": "session",
            "ada:category": "ICP-MS Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": 1200,
            "schema:unitText": "W",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Carrier Gas (He) Flow Rate",
            "schema:valueName": "carrierGasHeFlowRate",
            "ada:fieldScope": "session",
            "ada:category": "ICP-MS Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": 0.9,
            "schema:unitText": "L/min",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Carrier Gas (Ar) Flow Rate",
            "schema:valueName": "carrierGasArFlowRate",
            "ada:fieldScope": "session",
            "ada:category": "ICP-MS Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": 0.8,
            "schema:unitText": "L/min",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Signal Smoothing",
            "schema:valueName": "signalSmoothing",
            "ada:fieldScope": "method",
            "ada:category": "ICP-MS Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": true,
            "schema:valueRequired": false,
            "schema:defaultValue": "Glass smoothing device",
            "ada:tier": "R"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Oxide Production (ThO/Th)",
            "schema:valueName": "oxideProduction",
            "ada:fieldScope": "session",
            "ada:category": "ICP-MS Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": "ca. 0.7%",
            "ada:tier": "M"
          }
        ]
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Laser ablation calibration",
        "schema:position": 3,
        "schema:description": "Calibrate using NIST612 as primary reference material. Verify with secondary standards NIST610, ATHO-G, and StHs6/80-G.",
        "schema:instrument": [
          {
            "@type": [
              "schema:DefinedTerm"
            ],
            "schema:name": "NIST SRM 612",
            "schema:description": "Trace Elements in Glass (nominal 50 ppm)",
            "ada:reagentRole": "primaryStandard",
            "schema:citation": "Jochum et al. (2011), Geostandards and Geoanalytical Research, 35(4): 397\u00e2\u20ac\u201c429.",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:DefinedTerm"
            ],
            "schema:name": "NIST SRM 610",
            "schema:description": "Trace Elements in Glass (nominal 500 ppm)",
            "ada:reagentRole": "secondaryStandard",
            "schema:citation": "Jochum et al. (2011), Geostandards and Geoanalytical Research, 35(4): 397\u00e2\u20ac\u201c429.",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:DefinedTerm"
            ],
            "schema:name": "ATHO-G",
            "schema:description": "MPI-DING Icelandic rhyolite glass",
            "ada:reagentRole": "secondaryStandard",
            "schema:citation": "Jochum et al. (2006), Geochemistry Geophysics Geosystems, 7(2).",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          },
          {
            "@type": [
              "schema:DefinedTerm"
            ],
            "schema:name": "StHs6/80-G",
            "schema:description": "MPI-DING St. Helens dacite glass",
            "ada:reagentRole": "secondaryStandard",
            "schema:citation": "Jochum et al. (2006), Geochemistry Geophysics Geosystems, 7(2).",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q2356542"
              }
            ]
          }
        ]
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Laser ablation data acquisition",
        "schema:position": 4,
        "schema:description": "Ablate sample in point mode with 15\u00e2\u20ac\u201c20 um spot. 30 s gas blank followed by 40 s ablation. Helium carrier gas transports aerosol to ICP-MS via signal smoothing device.",
        "schema:object": {
          "@id": "#preparedMount"
        },
        "schema:additionalProperty": [
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Laser Wavelength",
            "schema:valueName": "laserWavelength",
            "ada:fieldScope": "method",
            "ada:category": "Laser Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": true,
            "schema:valueRequired": true,
            "schema:defaultValue": "193 nm (ArF excimer)",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Laser Spot Width",
            "schema:valueName": "laserSpotWidth",
            "ada:fieldScope": "session",
            "ada:category": "Laser Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": "15; 20",
            "schema:description": "Spot width in um; multiple values if varied during session.",
            "schema:unitText": "um",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Laser Spot Path Geometry",
            "schema:valueName": "laserSpotPathGeometry",
            "schema:inDefinedTermSet": {
              "@id": "https://vocab.onegeochemistry.org/laicpms/spot-geometries"
            },
            "ada:fieldScope": "session",
            "ada:category": "Laser Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": "point",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Laser Energy",
            "schema:valueName": "laserEnergy",
            "ada:fieldScope": "session",
            "ada:category": "Laser Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": 0.001,
            "schema:unitText": "mJ",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Laser Pulse Time",
            "schema:valueName": "laserPulseTime",
            "ada:fieldScope": "method",
            "ada:category": "Laser Conditions",
            "ada:dataType": "string",
            "schema:readonlyValue": true,
            "schema:valueRequired": true,
            "schema:defaultValue": "7 ns",
            "ada:tier": "M"
          },
          {
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:name": "Repetition Rate",
            "schema:valueName": "repetitionRate",
            "ada:fieldScope": "session",
            "ada:category": "Laser Conditions",
            "ada:dataType": "number",
            "schema:readonlyValue": false,
            "schema:valueRequired": true,
            "schema:defaultValue": 5,
            "schema:unitText": "Hz",
            "ada:tier": "M"
          }
        ],
        "schema:result": {
          "@id": "#rawSignals"
        }
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:position": 5,
        "schema:description": "Process raw time-resolved signals in Iolite 4. Background subtraction using 30 s pre-ablation gas blank. Normalize to NIST612 with Si as internal standard. Calculate concentrations and sample-individual detection limits per Pettke et al. (2012).",
        "schema:object": {
          "@id": "#rawSignals"
        },
        "schema:result": {
          "@id": "#quantifiedConcentrations"
        },
        "schema:instrument": [
          {
            "@type": [
              "schema:SoftwareApplication"
            ],
            "schema:name": "Iolite",
            "schema:version": "4",
            "ada:toolRole": "dataReduction",
            "schema:additionalType": [
              {
                "@id": "https://www.wikidata.org/entity/Q7397"
              }
            ]
          }
        ]
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Quality control",
        "schema:position": 6,
        "schema:description": "Secondary standards (NIST610, ATHO-G, StHs6/80-G) analysed interspersed with unknowns in ratio 2 calibration / 4 QC / 15 unknowns. Drift monitored via repeated NIST612 analyses throughout session.",
        "schema:object": {
          "@id": "#quantifiedConcentrations"
        },
        "dqv:hasQualityMeasurement": [
          {
            "@type": [
              "dqv:QualityMeasurement"
            ],
            "dqv:isMeasurementOf": "oxide production",
            "dqv:value": "ThO/Th ca. 0.7%"
          },
          {
            "@type": [
              "dqv:QualityMeasurement"
            ],
            "dqv:isMeasurementOf": "detection limit method",
            "dqv:value": "Sample-individual LOD per Pettke et al. (2012)"
          }
        ]
      }
    ]
  },
  "schema:additionalProperty": [
    {
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:name": "CU routine tephra glass version 1.0 with 6nA",
      "schema:valueName": "additionalNotes",
      "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
      "schema:propertyID": [
        {
          "@type": [
            "schema:DefinedTerm"
          ],
          "schema:name": "CU routine tephra glass version 1.0 with 6nA",
          "schema:identifier": {
            "@type": [
              "schema:PropertyValue"
            ],
            "schema:value": "NMNH 111312/444",
            "schema:url": "https://iolite-software.com/"
          },
          "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques",
          "schema:termCode": "xenon"
        }
      ],
      "schema:inDefinedTermSet": {
        "@type": [
          "schema:CreativeWork"
        ],
        "schema:name": "CU routine tephra glass version 1.0 with 6nA",
        "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
        "schema:url": "https://iolite-software.com/"
      },
      "schema:defaultValue": "Water by difference included in x-ray matrix corrections for improved accuracy on hydrated glasses; offline multi-standard blank correction; offline standards-based normalization",
      "schema:readonlyValue": true,
      "schema:valueRequired": false,
      "schema:minValue": 1,
      "schema:maxValue": 200,
      "schema:stepValue": 15.0,
      "schema:valuePattern": "synthetic schema:valuePattern",
      "schema:multipleValues": true,
      "ada:fieldScope": "method",
      "ada:category": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "CU routine tephra glass version 1.0 with 6nA",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "ex:schema-propertyID/schema-additionalProperty-0-ada-category-schema-identifier-s"
          },
          "schema:value": "NMNH 111312/444",
          "schema:url": "https://iolite-software.com/"
        },
        "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques",
        "schema:termCode": "xenon"
      },
      "ada:dataType": "string",
      "schema:unitText": "kV",
      "schema:unitCode": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "CU routine tephra glass version 1.0 with 6nA",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "ex:schema-propertyID/schema-additionalProperty-0-schema-unitCode-schema-identifie"
          },
          "schema:value": "NMNH 111312/444",
          "schema:url": "https://iolite-software.com/"
        },
        "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques",
        "schema:termCode": "xenon"
      },
      "ada:cdifPropertyPath": "#/schema:variableMeasured/schema:name",
      "ada:tier": "M"
    },
    {
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:name": "Accelerating Voltage",
      "schema:valueName": "acceleratingVoltage",
      "ada:fieldScope": "method",
      "ada:category": "Beam Conditions",
      "ada:dataType": "number",
      "schema:readonlyValue": true,
      "schema:valueRequired": true,
      "schema:defaultValue": 15,
      "schema:unitText": "kV",
      "ada:tier": "M"
    },
    {
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:name": "Beam Current",
      "schema:valueName": "beamCurrent",
      "ada:fieldScope": "method",
      "ada:category": "Beam Conditions",
      "ada:dataType": "number",
      "schema:readonlyValue": true,
      "schema:valueRequired": true,
      "schema:defaultValue": 6,
      "schema:minValue": 1,
      "schema:maxValue": 200,
      "schema:unitText": "nA",
      "ada:tier": "M"
    },
    {
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:name": "Beam Diameter",
      "schema:valueName": "beamDiameter",
      "ada:fieldScope": "session",
      "ada:category": "Beam Conditions",
      "ada:dataType": "number",
      "schema:readonlyValue": false,
      "schema:valueRequired": true,
      "schema:defaultValue": 10,
      "schema:minValue": 0,
      "schema:maxValue": 50,
      "schema:unitText": "um",
      "ada:tier": "M"
    },
    {
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:name": "Beam Damage Minimization",
      "schema:valueName": "beamDamageMinimization",
      "schema:inDefinedTermSet": {
        "@id": "https://vocab.onegeochemistry.org/epma/beam-damage-methods"
      },
      "ada:fieldScope": "method",
      "ada:category": "Beam Conditions",
      "ada:dataType": "string",
      "schema:readonlyValue": true,
      "schema:valueRequired": false,
      "schema:defaultValue": "Si, Al, Na acquired first; 6-7 time intervals for TDI correction",
      "ada:tier": "R"
    },
    {
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:name": "Matrix Correction Model",
      "schema:valueName": "matrixCorrectionModel",
      "schema:propertyID": [
        {
          "@id": "https://vocab.onegeochemistry.org/epma/matrix-correction"
        }
      ],
      "schema:inDefinedTermSet": {
        "@id": "https://vocab.onegeochemistry.org/epma/matrix-correction-models"
      },
      "ada:fieldScope": "method",
      "ada:category": "Data Processing",
      "ada:dataType": "string",
      "schema:readonlyValue": true,
      "schema:valueRequired": true,
      "schema:defaultValue": "Armstrong/Packwood-Brown 1981 MAS Phi(pz) with CITZMU MACs",
      "ada:tier": "M"
    }
  ],
  "ada:targetSpeciesTemplate": {
    "ada:targetSpeciesColumns": [
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "CU routine tephra glass version 1.0 with 6nA",
        "schema:valueName": "targetSpecies",
        "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
        "schema:propertyID": [
          {
            "@type": [
              "schema:DefinedTerm"
            ],
            "schema:name": "CU routine tephra glass version 1.0 with 6nA",
            "schema:identifier": {
              "@type": [
                "schema:PropertyValue"
              ],
              "schema:value": "NMNH 111312/444",
              "schema:url": "https://iolite-software.com/"
            },
            "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques",
            "schema:termCode": "xenon"
          }
        ],
        "schema:inDefinedTermSet": {
          "@type": [
            "schema:CreativeWork"
          ],
          "schema:name": "CU routine tephra glass version 1.0 with 6nA",
          "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
          "schema:url": "https://iolite-software.com/"
        },
        "schema:defaultValue": "Water by difference included in x-ray matrix corrections for improved accuracy on hydrated glasses; offline multi-standard blank correction; offline standards-based normalization",
        "schema:readonlyValue": true,
        "schema:valueRequired": true,
        "schema:minValue": 1,
        "schema:maxValue": 200,
        "schema:valuePattern": "synthetic schema:valuePattern",
        "ada:dataType": "string",
        "schema:unitText": "kV",
        "ada:tier": "M",
        "ada:cdifPropertyPath": "#/schema:variableMeasured/schema:name"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Beam Current (nA)",
        "schema:valueName": "beamCurrent",
        "ada:dataType": "number",
        "schema:valueRequired": true,
        "schema:minValue": 1,
        "schema:maxValue": 200,
        "schema:unitText": "nA",
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Spectrometer",
        "schema:valueName": "spectrometer",
        "ada:dataType": "string",
        "schema:valueRequired": false,
        "ada:tier": "R"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Sequence",
        "schema:valueName": "sequence",
        "ada:dataType": "integer",
        "schema:valueRequired": false,
        "ada:tier": "R"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Diffracting Crystal",
        "schema:valueName": "diffractingCrystal",
        "schema:inDefinedTermSet": {
          "@id": "https://vocab.onegeochemistry.org/epma/diffracting-crystals"
        },
        "ada:dataType": "string",
        "schema:valueRequired": true,
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Detector Type",
        "schema:valueName": "detectorType",
        "ada:dataType": "string",
        "schema:valueRequired": false,
        "ada:tier": "R",
        "schema:inDefinedTermSet": {
          "@type": "schema:DefinedTermSet",
          "schema:hasDefinedTerm": [
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "xenon",
              "schema:name": "xenon"
            },
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "P-10",
              "schema:name": "P-10"
            },
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "SDD",
              "schema:name": "SDD"
            },
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "Si(Li)",
              "schema:name": "Si(Li)"
            },
            {
              "@type": "schema:DefinedTerm",
              "schema:termCode": "Other",
              "schema:name": "Other"
            }
          ],
          "schema:name": "Detector Type vocabulary"
        }
      }
    ],
    "ada:defaultTargetSpecies": [
      "SiO2",
      {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "TiO2",
        "schema:termCode": "TiO2",
        "schema:inDefinedTermSet": "https://w3id.org/ada/vocab/analyte"
      },
      {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "Al2O3",
        "schema:termCode": "Al2O3",
        "schema:inDefinedTermSet": "https://w3id.org/ada/vocab/analyte"
      },
      {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "Cr2O3",
        "schema:termCode": "Cr2O3",
        "schema:inDefinedTermSet": "https://w3id.org/ada/vocab/analyte"
      }
    ]
  },
  "ada:monitoredPropertyTemplate": {
    "ada:monitoredPropertyColumns": [
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "CU routine tephra glass version 1.0 with 6nA",
        "schema:valueName": "monitoredProperty",
        "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
        "schema:propertyID": [
          {
            "@type": [
              "schema:DefinedTerm"
            ],
            "schema:name": "CU routine tephra glass version 1.0 with 6nA",
            "schema:identifier": {
              "@type": [
                "schema:PropertyValue"
              ],
              "schema:value": "NMNH 111312/444",
              "schema:url": "https://iolite-software.com/"
            },
            "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques",
            "schema:termCode": "xenon"
          }
        ],
        "schema:inDefinedTermSet": {
          "@type": [
            "schema:CreativeWork"
          ],
          "schema:name": "CU routine tephra glass version 1.0 with 6nA",
          "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
          "schema:url": "https://iolite-software.com/"
        },
        "schema:defaultValue": "Water by difference included in x-ray matrix corrections for improved accuracy on hydrated glasses; offline multi-standard blank correction; offline standards-based normalization",
        "schema:readonlyValue": true,
        "schema:valueRequired": true,
        "schema:minValue": 1,
        "schema:maxValue": 200,
        "schema:valuePattern": "synthetic schema:valuePattern",
        "ada:dataType": "string",
        "schema:unitText": "kV",
        "ada:tier": "M",
        "ada:cdifPropertyPath": "#/schema:variableMeasured/schema:name"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Monitored Property Role",
        "schema:valueName": "monitoredPropertyRole",
        "schema:description": "Why this property is monitored: Target | Interference monitor | Internal standard | Phase monitor | Mass-bias monitor. Several values where one monitored property serves more than one purpose. amds-ldeo/tapp#23.",
        "ada:dataType": "string",
        "schema:readonlyValue": true
      }
    ],
    "ada:defaultMonitoredProperties": [
      {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "CU routine tephra glass version 1.0 with 6nA",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "ex:schema-propertyID/ada-monitoredPropertyTemplate-ada-defaultMonitoredProperties"
          },
          "schema:value": "NMNH 111312/444",
          "schema:url": "https://iolite-software.com/"
        },
        "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques",
        "schema:termCode": "xenon"
      },
      {
        "monitoredProperty": "\u2075\u2076Fe",
        "targetSpecies": "Fe",
        "monitoredPropertyRole": [
          "Target",
          "Internal standard"
        ]
      }
    ]
  },
  "ada:reportedPropertyTemplate": {
    "ada:reportedPropertyColumns": [
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "CU routine tephra glass version 1.0 with 6nA",
        "schema:valueName": "reportedProperty",
        "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
        "schema:propertyID": [
          {
            "@type": [
              "schema:DefinedTerm"
            ],
            "schema:name": "CU routine tephra glass version 1.0 with 6nA",
            "schema:identifier": {
              "@type": [
                "schema:PropertyValue"
              ],
              "schema:value": "NMNH 111312/444",
              "schema:url": "https://iolite-software.com/"
            },
            "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques",
            "schema:termCode": "xenon"
          }
        ],
        "schema:inDefinedTermSet": {
          "@type": [
            "schema:CreativeWork"
          ],
          "schema:name": "CU routine tephra glass version 1.0 with 6nA",
          "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
          "schema:url": "https://iolite-software.com/"
        },
        "schema:defaultValue": "Water by difference included in x-ray matrix corrections for improved accuracy on hydrated glasses; offline multi-standard blank correction; offline standards-based normalization",
        "schema:readonlyValue": true,
        "schema:valueRequired": true,
        "schema:minValue": 1,
        "schema:maxValue": 200,
        "schema:valuePattern": "synthetic schema:valuePattern",
        "ada:dataType": "string",
        "schema:unitText": "kV",
        "ada:tier": "M",
        "ada:cdifPropertyPath": "#/schema:variableMeasured/schema:name"
      }
    ],
    "ada:defaultReportedProperties": [
      {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "CU routine tephra glass version 1.0 with 6nA",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "ex:schema-propertyID/ada-reportedPropertyTemplate-ada-defaultReportedProperties-0"
          },
          "schema:value": "NMNH 111312/444",
          "schema:url": "https://iolite-software.com/"
        },
        "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques",
        "schema:termCode": "xenon"
      }
    ]
  },
  "ada:standardTemplate": {
    "ada:standardColumns": [
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Reference Material",
        "schema:valueName": "standard",
        "schema:description": "The standard named in this row. One row per standard; what each one calibrates is the assignment table, which is not built yet (tapp#22).",
        "ada:dataType": "string",
        "schema:readonlyValue": true,
        "schema:valueRequired": true,
        "ada:tier": "M",
        "ada:cdifPropertyPath": "#/schema:variableMeasured/schema:name"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Reference Material Type",
        "schema:valueName": "referenceMaterialType",
        "schema:description": "The standard's OWN material -- its matrix, not a target material of the procedure.",
        "ada:dataType": "string",
        "ada:tier": "R"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Reference Material Identifier",
        "schema:valueName": "referenceMaterialIdentifier",
        "schema:description": "Registered identifier for the specific material, where one exists.",
        "ada:dataType": "string",
        "ada:tier": "R"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Reference Value Source",
        "schema:valueName": "referenceValueSource",
        "schema:description": "Citation for the accepted values used for this standard.",
        "ada:dataType": "string",
        "ada:tier": "M"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Reference Value",
        "schema:valueName": "referenceValue",
        "schema:description": "The accepted value itself, for the reported property this row is about. Delivered in tapp 2a96259. NOT populated on the rows below, for two reasons recorded in this template's description: the workbook types it \"Numeric + unit\" and a row is a flat object of scalar cells, so there is nowhere per-cell to state the unit (asked for as amds-ldeo/tapp#25); and the rows here are one per standard rather than one per (standard, reported property) pair, because no reportedProperty key column is declared yet.",
        "ada:dataType": "number",
        "ada:tier": "R"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Reference Value Uncertainty",
        "schema:valueName": "referenceValueUncertainty",
        "schema:description": "The uncertainty on the accepted value. Same two reasons as referenceValue: no per-cell unit (amds-ldeo/tapp#25) and no reportedProperty key column yet.",
        "ada:dataType": "number",
        "ada:tier": "R"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Reference Value Uncertainty Basis",
        "schema:valueName": "referenceValueUncertaintyBasis",
        "schema:description": "What the uncertainty means -- 1s, 2s, 2SE, a 95% confidence interval, or expanded with k=2. Unitless, so this one is complete as it stands.",
        "ada:dataType": "string",
        "ada:tier": "R"
      }
    ],
    "ada:defaultStandards": [
      {
        "standard": "CU routine tephra glass version 1.0 with 6nA",
        "referenceMaterialType": "rhyolitic glass",
        "referenceMaterialIdentifier": "in-house, unregistered",
        "referenceValueSource": "in-house characterization, this laboratory"
      },
      {
        "standard": "Albite",
        "referenceMaterialType": "albite (plagioclase feldspar)",
        "referenceMaterialIdentifier": "in-house, unregistered",
        "referenceValueSource": "in-house characterization, this laboratory"
      },
      {
        "standard": "Kaersutite amphibole",
        "referenceMaterialType": "kaersutite amphibole",
        "referenceMaterialIdentifier": "NMNH 143965",
        "referenceValueSource": "Jarosewich, Nelen & Norberg 1980, Geostandards Newsletter 4, 43-47"
      },
      {
        "standard": "Lipari obsidian ID3506",
        "referenceMaterialType": "rhyolitic obsidian glass",
        "referenceMaterialIdentifier": "ID3506",
        "referenceValueSource": "Hunt & Hill 1996, Quaternary International 34-36, 229-241"
      },
      {
        "standard": "USGS BHVO-2g",
        "referenceMaterialType": "basaltic glass",
        "referenceMaterialIdentifier": "USGS BHVO-2G",
        "referenceValueSource": "Jochum et al. 2005, Geostandards and Geoanalytical Research 29, 285-302"
      }
    ]
  },
  "dqv:hasQualityMeasurement": [
    {
      "@type": [
        "dqv:QualityMeasurement"
      ],
      "dqv:isMeasurementOf": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "CU routine tephra glass version 1.0 with 6nA",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "ex:schema-propertyID/dqv-hasQualityMeasurement-0-dqv-isMeasurementOf-schema-ident"
          },
          "schema:value": "NMNH 111312/444",
          "schema:url": "https://iolite-software.com/"
        },
        "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques",
        "schema:termCode": "xenon"
      },
      "dqv:value": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "CU routine tephra glass version 1.0 with 6nA",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "ex:schema-propertyID/dqv-hasQualityMeasurement-0-dqv-value-schema-identifier-sche"
          },
          "schema:value": "NMNH 111312/444",
          "schema:url": "https://iolite-software.com/"
        },
        "schema:inDefinedTermSet": "https://vocab.onegeochemistry.org/techniques",
        "schema:termCode": "xenon"
      }
    },
    {
      "@type": [
        "dqv:QualityMeasurement"
      ],
      "dqv:isMeasurementOf": "analytical precision (1-sigma)",
      "dqv:value": "Reported per element on secondary standards; see relatedLink publications"
    },
    {
      "@type": [
        "dqv:QualityMeasurement"
      ],
      "dqv:isMeasurementOf": "analytical reproducibility",
      "dqv:value": "Davis et al. (2017) report reproducibility on spinels PS211, PS212, OC231350, KLB8304"
    },
    {
      "@type": [
        "dqv:QualityMeasurement"
      ],
      "dqv:isMeasurementOf": "oxide production",
      "dqv:value": "ThO/Th ca. 0.7%"
    },
    {
      "@type": [
        "dqv:QualityMeasurement"
      ],
      "dqv:isMeasurementOf": "detection limit method",
      "dqv:value": "Sample-individual LOD per Pettke et al. (2012)"
    }
  ],
  "schema:relatedLink": [
    {
      "@type": [
        "schema:CreativeWork"
      ],
      "schema:name": "CU routine tephra glass version 1.0 with 6nA",
      "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
      "schema:url": "https://iolite-software.com/"
    }
  ],
  "schema:funding": [
    {
      "@id": "ex:MonetaryGrant/schema-funding-0",
      "@type": [
        "schema:MonetaryGrant"
      ],
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "ex:schema-propertyID/schema-funding-0-schema-identifier-schema-propertyID"
        },
        "schema:value": "NMNH 111312/444",
        "schema:url": "https://iolite-software.com/"
      },
      "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
      "schema:name": "CU routine tephra glass version 1.0 with 6nA",
      "schema:funder": {
        "@id": "ex:Organization/schema-funding-0-schema-funder",
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "Deutsche Forschungsgemeinschaft (DFG)",
        "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "ex:schema-propertyID/schema-funding-0-schema-funder-schema-identifier-schema-prop"
          },
          "schema:value": "NMNH 111312/444",
          "schema:url": "https://iolite-software.com/"
        },
        "schema:alternateName": [
          "synthetic schema:alternateName"
        ],
        "schema:affiliation": {
          "@id": "ex:Organization/schema-funding-0-schema-funder-schema-affiliation",
          "@type": [
            "schema:Organization"
          ],
          "schema:additionalType": [
            {
              "@id": "ada:EPMAInstrument"
            },
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "CU routine tephra glass version 1.0 with 6nA",
          "schema:alternateName": [
            "synthetic schema:alternateName"
          ],
          "schema:description": "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows",
          "schema:identifier": {
            "@type": [
              "schema:PropertyValue"
            ],
            "schema:propertyID": "synthetic schema:propertyID",
            "schema:value": "NMNH 111312/444",
            "schema:url": "https://iolite-software.com/"
          },
          "schema:sameAs": [
            {
              "@id": "ex:schema-sameAs-0/schema-funding-0-schema-funder-schema-affiliation-schema-sam"
            }
          ]
        },
        "schema:contactPoint": {
          "@type": [
            "schema:ContactPoint"
          ],
          "schema:email": "metadata@example.org"
        },
        "schema:sameAs": [
          {
            "@id": "ex:schema-sameAs-0/schema-funding-0-schema-funder-schema-sameAs-0"
          }
        ]
      }
    },
    {
      "@type": [
        "schema:MonetaryGrant"
      ],
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:value": "DFG INST 216/1019-1 FUGG no. 665508"
      },
      "schema:funder": {
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "Deutsche Forschungsgemeinschaft (DFG)"
      }
    }
  ],
  "schema:variableMeasured": [
    {
      "@type": [
        "prov:Plan"
      ],
      "schema:name": "CU routine tephra glass version 1.0 with 6nA",
      "ada:dataType": "string",
      "schema:defaultValue": "Water by difference included in x-ray matrix corrections for improved accuracy on hydrated glasses; offline multi-standard blank correction; offline standards-based normalization",
      "schema:value": "NMNH 111312/444"
    }
  ],
  "ada:calibrationAssignmentTemplate": {
    "ada:calibrationAssignmentColumns": [
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Target Material",
        "schema:valueName": "targetMaterial",
        "schema:description": "First half of the row key: the material the assignment applies to. Reused from the target-material table, so a row joins to it on the name that table already uses.",
        "ada:dataType": "string",
        "schema:readonlyValue": true,
        "schema:valueRequired": true,
        "ada:tier": "M",
        "ada:cdifPropertyPath": "#/schema:variableMeasured/schema:name"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Target Species",
        "schema:valueName": "targetSpecies",
        "schema:description": "Second half of the row key. Without it a row names no assignment: 'olivine' alone does not say which species.",
        "ada:dataType": "string",
        "schema:readonlyValue": true,
        "schema:valueRequired": true,
        "ada:tier": "M",
        "ada:cdifPropertyPath": "#/schema:variableMeasured/schema:name"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Calibration Standard",
        "schema:valueName": "calibrationStandard",
        "schema:description": "The primary-calibration role. The role IS this column's identity, not a value in a role column -- so a standard serving as primary for one phase and secondary for another is two rows differing in which column is filled.",
        "ada:dataType": "string",
        "ada:tier": "R"
      },
      {
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "Quality-Control Standards",
        "schema:valueName": "qualityControlStandards",
        "schema:description": "The secondary (quality-control) role. Values name entries in ada:defaultStandards; the standard's own facts stay in the standards table.",
        "ada:dataType": "string",
        "ada:tier": "R"
      }
    ],
    "ada:defaultCalibrationAssignments": [
      {
        "targetMaterial": "olivine",
        "targetSpecies": "Mg",
        "calibrationStandard": "USNM San Carlos olivine 111312",
        "qualityControlStandards": "Springwater olivine"
      },
      {
        "targetMaterial": "olivine",
        "targetSpecies": "Fe",
        "calibrationStandard": "USNM San Carlos olivine 111312",
        "qualityControlStandards": "Springwater olivine"
      },
      {
        "targetMaterial": "kaersutite amphibole",
        "targetSpecies": "Si",
        "calibrationStandard": "Kaersutite amphibole",
        "qualityControlStandards": "Lipari obsidian ID3506"
      }
    ]
  }
}
```

#### ttl
```ttl
@prefix ada: <https://ada.astromat.org/metadata/> .
@prefix bios: <https://bioschemas.org/> .
@prefix dqv: <http://www.w3.org/ns/dqv#> .
@prefix ns1: <geosparql:> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix schema1: <http://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://registry.onegeochemistry.org/methods/concord-glass-v1-0-6> a schema1:Action,
        schema1:HowTo,
        prov:Plan,
        ada:TAPPDefinition,
        bios:LabProtocol ;
    schema1:actionProcess [ a schema1:HowTo ;
            schema1:name "LA-ICP-MS volcanic glass trace element workflow" ;
            schema1:step [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalProperty [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue "15; 20" ;
                            schema1:description "Spot width in um; multiple values if varied during session." ;
                            schema1:name "Laser Spot Width" ;
                            schema1:readonlyValue false ;
                            schema1:unitText "um" ;
                            schema1:valueName "laserSpotWidth" ;
                            schema1:valueRequired true ;
                            ada:category "Laser Conditions" ;
                            ada:dataType "string" ;
                            ada:fieldScope "session" ;
                            ada:tier "M" ],
                        [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue "193 nm (ArF excimer)" ;
                            schema1:name "Laser Wavelength" ;
                            schema1:readonlyValue true ;
                            schema1:valueName "laserWavelength" ;
                            schema1:valueRequired true ;
                            ada:category "Laser Conditions" ;
                            ada:dataType "string" ;
                            ada:fieldScope "method" ;
                            ada:tier "M" ],
                        [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue 5 ;
                            schema1:name "Repetition Rate" ;
                            schema1:readonlyValue false ;
                            schema1:unitText "Hz" ;
                            schema1:valueName "repetitionRate" ;
                            schema1:valueRequired true ;
                            ada:category "Laser Conditions" ;
                            ada:dataType "number" ;
                            ada:fieldScope "session" ;
                            ada:tier "M" ],
                        [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue "7 ns" ;
                            schema1:name "Laser Pulse Time" ;
                            schema1:readonlyValue true ;
                            schema1:valueName "laserPulseTime" ;
                            schema1:valueRequired true ;
                            ada:category "Laser Conditions" ;
                            ada:dataType "string" ;
                            ada:fieldScope "method" ;
                            ada:tier "M" ],
                        [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue "point" ;
                            schema1:inDefinedTermSet <https://vocab.onegeochemistry.org/laicpms/spot-geometries> ;
                            schema1:name "Laser Spot Path Geometry" ;
                            schema1:readonlyValue false ;
                            schema1:valueName "laserSpotPathGeometry" ;
                            schema1:valueRequired true ;
                            ada:category "Laser Conditions" ;
                            ada:dataType "string" ;
                            ada:fieldScope "session" ;
                            ada:tier "M" ],
                        [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue 1e-03 ;
                            schema1:name "Laser Energy" ;
                            schema1:readonlyValue false ;
                            schema1:unitText "mJ" ;
                            schema1:valueName "laserEnergy" ;
                            schema1:valueRequired true ;
                            ada:category "Laser Conditions" ;
                            ada:dataType "number" ;
                            ada:fieldScope "session" ;
                            ada:tier "M" ] ;
                    schema1:description "Ablate sample in point mode with 15â€“20 um spot. 30 s gas blank followed by 40 s ablation. Helium carrier gas transports aerosol to ICP-MS via signal smoothing device." ;
                    schema1:name "Laser ablation data acquisition" ;
                    schema1:object <file:///github/workspace/#preparedMount> ;
                    schema1:position 4 ;
                    schema1:result <file:///github/workspace/#rawSignals> ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalProperty [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue 9e-01 ;
                            schema1:name "Carrier Gas (He) Flow Rate" ;
                            schema1:readonlyValue false ;
                            schema1:unitText "L/min" ;
                            schema1:valueName "carrierGasHeFlowRate" ;
                            schema1:valueRequired true ;
                            ada:category "ICP-MS Conditions" ;
                            ada:dataType "number" ;
                            ada:fieldScope "session" ;
                            ada:tier "M" ],
                        [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue 1200 ;
                            schema1:name "RF Power" ;
                            schema1:readonlyValue false ;
                            schema1:unitText "W" ;
                            schema1:valueName "rfPower" ;
                            schema1:valueRequired true ;
                            ada:category "ICP-MS Conditions" ;
                            ada:dataType "number" ;
                            ada:fieldScope "session" ;
                            ada:tier "M" ],
                        [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue "Glass smoothing device" ;
                            schema1:name "Signal Smoothing" ;
                            schema1:readonlyValue true ;
                            schema1:valueName "signalSmoothing" ;
                            schema1:valueRequired false ;
                            ada:category "ICP-MS Conditions" ;
                            ada:dataType "string" ;
                            ada:fieldScope "method" ;
                            ada:tier "R" ],
                        [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue "ca. 0.7%" ;
                            schema1:name "Oxide Production (ThO/Th)" ;
                            schema1:readonlyValue false ;
                            schema1:valueName "oxideProduction" ;
                            schema1:valueRequired true ;
                            ada:category "ICP-MS Conditions" ;
                            ada:dataType "string" ;
                            ada:fieldScope "session" ;
                            ada:tier "M" ],
                        [ a schema1:PropertyValueSpecification ;
                            schema1:defaultValue 8e-01 ;
                            schema1:name "Carrier Gas (Ar) Flow Rate" ;
                            schema1:readonlyValue false ;
                            schema1:unitText "L/min" ;
                            schema1:valueName "carrierGasArFlowRate" ;
                            schema1:valueRequired true ;
                            ada:category "ICP-MS Conditions" ;
                            ada:dataType "number" ;
                            ada:fieldScope "session" ;
                            ada:tier "M" ] ;
                    schema1:description "Tune ICP-MS using auto-tune function on line scan of NIST612. Optimize for maximum sensitivity while minimizing oxide production (ThO/Th ~0.7%)." ;
                    schema1:name "ICP-MS tuning and optimization" ;
                    schema1:position 2 ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "Volcanic glass shards or tephra grains mounted in epoxy, polished to expose flat surfaces, and carbon coated for prior EPMA analysis of major elements (Si used as internal standard)." ;
                    schema1:name "Sample preparation" ;
                    schema1:position 1 ;
                    schema1:result <file:///github/workspace/#preparedMount> ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:description "Calibrate using NIST612 as primary reference material. Verify with secondary standards NIST610, ATHO-G, and StHs6/80-G." ;
                    schema1:instrument [ a schema1:DefinedTerm ;
                            schema1:additionalType <https://www.wikidata.org/entity/Q2356542> ;
                            schema1:citation "Jochum et al. (2006), Geochemistry Geophysics Geosystems, 7(2)." ;
                            schema1:description "MPI-DING Icelandic rhyolite glass" ;
                            schema1:name "ATHO-G" ;
                            ada:reagentRole "secondaryStandard" ],
                        [ a schema1:DefinedTerm ;
                            schema1:additionalType <https://www.wikidata.org/entity/Q2356542> ;
                            schema1:citation "Jochum et al. (2006), Geochemistry Geophysics Geosystems, 7(2)." ;
                            schema1:description "MPI-DING St. Helens dacite glass" ;
                            schema1:name "StHs6/80-G" ;
                            ada:reagentRole "secondaryStandard" ],
                        [ a schema1:DefinedTerm ;
                            schema1:additionalType <https://www.wikidata.org/entity/Q2356542> ;
                            schema1:citation "Jochum et al. (2011), Geostandards and Geoanalytical Research, 35(4): 397â€“429." ;
                            schema1:description "Trace Elements in Glass (nominal 50 ppm)" ;
                            schema1:name "NIST SRM 612" ;
                            ada:reagentRole "primaryStandard" ],
                        [ a schema1:DefinedTerm ;
                            schema1:additionalType <https://www.wikidata.org/entity/Q2356542> ;
                            schema1:citation "Jochum et al. (2011), Geostandards and Geoanalytical Research, 35(4): 397â€“429." ;
                            schema1:description "Trace Elements in Glass (nominal 500 ppm)" ;
                            schema1:name "NIST SRM 610" ;
                            ada:reagentRole "secondaryStandard" ] ;
                    schema1:name "Laser ablation calibration" ;
                    schema1:position 3 ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:description "Process raw time-resolved signals in Iolite 4. Background subtraction using 30 s pre-ablation gas blank. Normalize to NIST612 with Si as internal standard. Calculate concentrations and sample-individual detection limits per Pettke et al. (2012)." ;
                    schema1:instrument [ a schema1:SoftwareApplication ;
                            schema1:additionalType <https://www.wikidata.org/entity/Q7397> ;
                            schema1:name "Iolite" ;
                            schema1:version "4" ;
                            ada:toolRole "dataReduction" ] ;
                    schema1:name "Data processing" ;
                    schema1:object <file:///github/workspace/#rawSignals> ;
                    schema1:position 5 ;
                    schema1:result <file:///github/workspace/#quantifiedConcentrations> ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:description "Secondary standards (NIST610, ATHO-G, StHs6/80-G) analysed interspersed with unknowns in ratio 2 calibration / 4 QC / 15 unknowns. Drift monitored via repeated NIST612 analyses throughout session." ;
                    schema1:name "Quality control" ;
                    schema1:object <file:///github/workspace/#quantifiedConcentrations> ;
                    schema1:position 6 ;
                    dqv:hasQualityMeasurement [ a dqv:QualityMeasurement ;
                            dqv:isMeasurementOf "detection limit method" ;
                            dqv:value "Sample-individual LOD per Pettke et al. (2012)" ],
                        [ a dqv:QualityMeasurement ;
                            dqv:isMeasurementOf "oxide production" ;
                            dqv:value "ThO/Th ca. 0.7%" ] ] ] ;
    schema1:additionalProperty [ a schema1:PropertyValueSpecification ;
            schema1:defaultValue 10 ;
            schema1:maxValue 50 ;
            schema1:minValue 0 ;
            schema1:name "Beam Diameter" ;
            schema1:readonlyValue false ;
            schema1:unitText "um" ;
            schema1:valueName "beamDiameter" ;
            schema1:valueRequired true ;
            ada:category "Beam Conditions" ;
            ada:dataType "number" ;
            ada:fieldScope "session" ;
            ada:tier "M" ],
        [ a schema1:PropertyValueSpecification ;
            schema1:defaultValue 15 ;
            schema1:name "Accelerating Voltage" ;
            schema1:readonlyValue true ;
            schema1:unitText "kV" ;
            schema1:valueName "acceleratingVoltage" ;
            schema1:valueRequired true ;
            ada:category "Beam Conditions" ;
            ada:dataType "number" ;
            ada:fieldScope "method" ;
            ada:tier "M" ],
        [ a schema1:PropertyValueSpecification ;
            schema1:defaultValue 6 ;
            schema1:maxValue 200 ;
            schema1:minValue 1 ;
            schema1:name "Beam Current" ;
            schema1:readonlyValue true ;
            schema1:unitText "nA" ;
            schema1:valueName "beamCurrent" ;
            schema1:valueRequired true ;
            ada:category "Beam Conditions" ;
            ada:dataType "number" ;
            ada:fieldScope "method" ;
            ada:tier "M" ],
        [ a schema1:PropertyValueSpecification ;
            schema1:defaultValue "Armstrong/Packwood-Brown 1981 MAS Phi(pz) with CITZMU MACs" ;
            schema1:inDefinedTermSet <https://vocab.onegeochemistry.org/epma/matrix-correction-models> ;
            schema1:name "Matrix Correction Model" ;
            schema1:propertyID <https://vocab.onegeochemistry.org/epma/matrix-correction> ;
            schema1:readonlyValue true ;
            schema1:valueName "matrixCorrectionModel" ;
            schema1:valueRequired true ;
            ada:category "Data Processing" ;
            ada:dataType "string" ;
            ada:fieldScope "method" ;
            ada:tier "M" ],
        [ a schema1:PropertyValueSpecification ;
            schema1:defaultValue "Si, Al, Na acquired first; 6-7 time intervals for TDI correction" ;
            schema1:inDefinedTermSet <https://vocab.onegeochemistry.org/epma/beam-damage-methods> ;
            schema1:name "Beam Damage Minimization" ;
            schema1:readonlyValue true ;
            schema1:valueName "beamDamageMinimization" ;
            schema1:valueRequired false ;
            ada:category "Beam Conditions" ;
            ada:dataType "string" ;
            ada:fieldScope "method" ;
            ada:tier "R" ],
        [ a schema1:PropertyValueSpecification ;
            schema1:defaultValue "Water by difference included in x-ray matrix corrections for improved accuracy on hydrated glasses; offline multi-standard blank correction; offline standards-based normalization" ;
            schema1:description "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows" ;
            schema1:inDefinedTermSet [ a schema1:CreativeWork ;
                    schema1:description "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows" ;
                    schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
                    schema1:url "https://iolite-software.com/" ] ;
            schema1:maxValue 200 ;
            schema1:minValue 1 ;
            schema1:multipleValues true ;
            schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
            schema1:propertyID [ a schema1:DefinedTerm ;
                    schema1:identifier [ a schema1:PropertyValue ;
                            schema1:url "https://iolite-software.com/" ;
                            schema1:value "NMNH 111312/444" ] ;
                    schema1:inDefinedTermSet "https://vocab.onegeochemistry.org/techniques" ;
                    schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
                    schema1:termCode "xenon" ] ;
            schema1:readonlyValue true ;
            schema1:stepValue 1.5e+01 ;
            schema1:unitCode [ a schema1:DefinedTerm ;
                    schema1:identifier [ a schema1:PropertyValue ;
                            schema1:propertyID <https://example.org/schema-propertyID/schema-additionalProperty-0-schema-unitCode-schema-identifie> ;
                            schema1:url "https://iolite-software.com/" ;
                            schema1:value "NMNH 111312/444" ] ;
                    schema1:inDefinedTermSet "https://vocab.onegeochemistry.org/techniques" ;
                    schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
                    schema1:termCode "xenon" ] ;
            schema1:unitText "kV" ;
            schema1:valueName "additionalNotes" ;
            schema1:valuePattern "synthetic schema:valuePattern" ;
            schema1:valueRequired false ;
            ada:category [ a schema1:DefinedTerm ;
                    schema1:identifier [ a schema1:PropertyValue ;
                            schema1:propertyID <https://example.org/schema-propertyID/schema-additionalProperty-0-ada-category-schema-identifier-s> ;
                            schema1:url "https://iolite-software.com/" ;
                            schema1:value "NMNH 111312/444" ] ;
                    schema1:inDefinedTermSet "https://vocab.onegeochemistry.org/techniques" ;
                    schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
                    schema1:termCode "xenon" ] ;
            ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
            ada:dataType "string" ;
            ada:fieldScope "method" ;
            ada:tier "M" ] ;
    schema1:additionalType ada:EPMAInstrument ;
    schema1:creator <https://example.org/Person/schema-creator> ;
    schema1:dateModified "synthetic schema:dateModified" ;
    schema1:datePublished "2011-10-20" ;
    schema1:description "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows" ;
    schema1:funding [ a schema1:MonetaryGrant ;
            schema1:funder [ a schema1:Organization ;
                    schema1:name "Deutsche Forschungsgemeinschaft (DFG)" ] ;
            schema1:identifier [ a schema1:PropertyValue ;
                    schema1:value "DFG INST 216/1019-1 FUGG no. 665508" ] ],
        <https://example.org/MonetaryGrant/schema-funding-0> ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://example.org/schema-propertyID/schema-identifier-schema-propertyID> ;
            schema1:url "https://iolite-software.com/" ;
            schema1:value "NMNH 111312/444" ] ;
    schema1:instrument [ a schema1:ChemicalSubstance ;
            schema1:additionalType <https://www.wikidata.org/entity/Q2356542> ;
            schema1:name "Albite" ;
            ada:reagentRole "primaryStandard" ],
        [ a schema1:ChemicalSubstance ;
            schema1:additionalType <https://www.wikidata.org/entity/Q2356542> ;
            schema1:name "Carbon" ;
            ada:reagentRole "coatingMaterial" ],
        [ a schema1:ChemicalSubstance ;
            schema1:additionalType <https://www.wikidata.org/entity/Q2356542> ;
            schema1:name "Kaersutite amphibole" ;
            ada:reagentRole "primaryStandard" ],
        [ a schema1:DefinedTerm ;
            schema1:additionalType <https://www.wikidata.org/entity/Q2356542> ;
            schema1:name "Lipari obsidian ID3506" ;
            ada:reagentRole "secondaryStandard" ],
        [ a schema1:DefinedTerm ;
            schema1:additionalType <https://www.wikidata.org/entity/Q2356542> ;
            schema1:name "USGS BHVO-2g" ;
            ada:reagentRole "secondaryStandard" ],
        [ a schema1:SoftwareApplication ;
            schema1:additionalType <https://www.wikidata.org/entity/Q7397> ;
            schema1:name "Iolite" ;
            schema1:url "https://iolite-software.com/" ;
            schema1:version "4" ;
            ada:toolRole "dataReduction" ],
        [ a schema1:SoftwareApplication ;
            schema1:additionalType <https://www.wikidata.org/entity/Q7397> ;
            schema1:name "Probe for EPMA" ;
            schema1:version "9.6.4" ;
            ada:toolRole "acquisition" ],
        [ a schema1:SoftwareApplication ;
            schema1:additionalType <https://www.wikidata.org/entity/Q7397> ;
            schema1:name "Probe for EPMA" ;
            schema1:version "9.6.4" ;
            ada:toolRole "dataReduction" ],
        [ a schema1:SoftwareApplication ;
            schema1:additionalType <https://www.wikidata.org/entity/Q7397> ;
            schema1:name "Probe for EPMA" ;
            ada:toolRole "acquisition" ],
        [ a schema1:SoftwareApplication ;
            schema1:additionalType <https://www.wikidata.org/entity/Q7397> ;
            schema1:name "Probe for EPMA" ;
            ada:toolRole "dataReduction" ],
        <https://example.org/DefinedTerm/schema-instrument-7>,
        <https://example.org/SoftwareApplication/schema-instrument-1>,
        <https://example.org/concord-glass-v1-0-6/instrument/instrument> ;
    schema1:location [ a schema1:Place ;
            ns1:hasGeometry [ a <sf:Point> ;
                    ns1:asWKT "POINT(-110.9558 32.2319)"^^<['geosparql:wktLiteral']> ;
                    ns1:crs <https://example.org/geosparql-crs/schema-location-geosparql-hasGeometry-geosparql-crs> ] ;
            schema1:additionalType <https://www.wikidata.org/wiki/Q483242> ;
            schema1:alternateName "Concord University, Athens, West Virginia, USA" ;
            schema1:geo [ a schema1:GeoCoordinates ;
                    schema1:latitude 1.5e+01 ;
                    schema1:longitude 1.5e+01 ] ;
            schema1:identifier [ a schema1:PropertyValue ;
                    schema1:propertyID <https://example.org/schema-propertyID/schema-location-schema-identifier-schema-propertyID> ;
                    schema1:url "https://iolite-software.com/" ;
                    schema1:value "NMNH 111312/444" ] ;
            schema1:name [ a schema1:DefinedTerm ;
                    schema1:identifier [ a schema1:PropertyValue ;
                            schema1:propertyID <https://example.org/schema-propertyID/schema-location-schema-name-schema-identifier-schema-propert> ;
                            schema1:url "https://iolite-software.com/" ;
                            schema1:value "NMNH 111312/444" ] ;
                    schema1:inDefinedTermSet "https://vocab.onegeochemistry.org/techniques" ;
                    schema1:name "xenon" ;
                    schema1:termCode "xenon" ] ;
            schema1:sameAs "NMNH 111312/444" ] ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:description "Laser Ablation Inductively Coupled Plasma Mass Spectrometry" ;
            schema1:inDefinedTermSet "https://vocab.onegeochemistry.org/techniques" ;
            schema1:name "LA-ICP-MS" ],
        [ a schema1:DefinedTerm ;
            schema1:identifier [ a schema1:PropertyValue ;
                    schema1:propertyID <https://example.org/schema-propertyID/schema-measurementTechnique-0-schema-identifier-schema-prope> ;
                    schema1:url "https://iolite-software.com/" ;
                    schema1:value "NMNH 111312/444" ] ;
            schema1:inDefinedTermSet "https://vocab.onegeochemistry.org/techniques" ;
            schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
            schema1:termCode "xenon" ],
        [ a schema1:DefinedTerm ;
            schema1:inDefinedTermSet "https://vocab.onegeochemistry.org/techniques" ;
            schema1:name "EPMA-WDS" ] ;
    schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
    schema1:object [ a schema1:DefinedTerm ;
            schema1:identifier [ a schema1:PropertyValue ;
                    schema1:propertyID <https://example.org/schema-propertyID/schema-object-0-schema-identifier-schema-propertyID> ;
                    schema1:url "https://iolite-software.com/" ;
                    schema1:value "NMNH 111312/444" ] ;
            schema1:inDefinedTermSet "https://vocab.onegeochemistry.org/techniques" ;
            schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
            schema1:termCode "xenon" ],
        [ a schema1:DefinedTerm ;
            schema1:inDefinedTermSet "https://vocab.onegeochemistry.org/materials" ;
            schema1:name "silicate glass" ],
        [ a schema1:DefinedTerm ;
            schema1:inDefinedTermSet "https://vocab.onegeochemistry.org/materials" ;
            schema1:name "spinel" ],
        <file:///github/workspace/#preparedMount>,
        <file:///github/workspace/#quantifiedResults>,
        <file:///github/workspace/#rawAnalyses> ;
    schema1:relatedLink [ a schema1:CreativeWork ;
            schema1:description "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows" ;
            schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
            schema1:url "https://iolite-software.com/" ] ;
    schema1:variableMeasured [ a prov:Plan ;
            schema1:defaultValue "Water by difference included in x-ray matrix corrections for improved accuracy on hydrated glasses; offline multi-standard blank correction; offline standards-based normalization" ;
            schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
            schema1:value "NMNH 111312/444" ;
            ada:dataType "string" ] ;
    schema1:version "1.0.6" ;
    dqv:hasQualityMeasurement [ a dqv:QualityMeasurement ;
            dqv:isMeasurementOf "analytical precision (1-sigma)" ;
            dqv:value "Reported per element on secondary standards; see relatedLink publications" ],
        [ a dqv:QualityMeasurement ;
            dqv:isMeasurementOf "analytical reproducibility" ;
            dqv:value "Davis et al. (2017) report reproducibility on spinels PS211, PS212, OC231350, KLB8304" ],
        [ a dqv:QualityMeasurement ;
            dqv:isMeasurementOf "detection limit method" ;
            dqv:value "Sample-individual LOD per Pettke et al. (2012)" ],
        [ a dqv:QualityMeasurement ;
            dqv:isMeasurementOf "oxide production" ;
            dqv:value "ThO/Th ca. 0.7%" ],
        [ a dqv:QualityMeasurement ;
            dqv:isMeasurementOf [ a schema1:DefinedTerm ;
                    schema1:identifier [ a schema1:PropertyValue ;
                            schema1:propertyID <https://example.org/schema-propertyID/dqv-hasQualityMeasurement-0-dqv-isMeasurementOf-schema-ident> ;
                            schema1:url "https://iolite-software.com/" ;
                            schema1:value "NMNH 111312/444" ] ;
                    schema1:inDefinedTermSet "https://vocab.onegeochemistry.org/techniques" ;
                    schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
                    schema1:termCode "xenon" ] ;
            dqv:value [ a schema1:DefinedTerm ;
                    schema1:identifier [ a schema1:PropertyValue ;
                            schema1:propertyID <https://example.org/schema-propertyID/dqv-hasQualityMeasurement-0-dqv-value-schema-identifier-sche> ;
                            schema1:url "https://iolite-software.com/" ;
                            schema1:value "NMNH 111312/444" ] ;
                    schema1:inDefinedTermSet "https://vocab.onegeochemistry.org/techniques" ;
                    schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
                    schema1:termCode "xenon" ] ] ;
    ada:calibrationAssignmentTemplate [ ada:calibrationAssignmentColumns [ a schema1:PropertyValueSpecification ;
                    schema1:description "First half of the row key: the material the assignment applies to. Reused from the target-material table, so a row joins to it on the name that table already uses." ;
                    schema1:name "Target Material" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "targetMaterial" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:description "Second half of the row key. Without it a row names no assignment: 'olivine' alone does not say which species." ;
                    schema1:name "Target Species" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "targetSpecies" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:description "The primary-calibration role. The role IS this column's identity, not a value in a role column -- so a standard serving as primary for one phase and secondary for another is two rows differing in which column is filled." ;
                    schema1:name "Calibration Standard" ;
                    schema1:valueName "calibrationStandard" ;
                    ada:dataType "string" ;
                    ada:tier "R" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:description "The secondary (quality-control) role. Values name entries in ada:defaultStandards; the standard's own facts stay in the standards table." ;
                    schema1:name "Quality-Control Standards" ;
                    schema1:valueName "qualityControlStandards" ;
                    ada:dataType "string" ;
                    ada:tier "R" ] ;
            ada:defaultCalibrationAssignments [ ],
                [ ],
                [ ] ] ;
    ada:monitoredPropertyTemplate [ ada:defaultMonitoredProperties [ ],
                [ a schema1:DefinedTerm ;
                    schema1:identifier [ a schema1:PropertyValue ;
                            schema1:propertyID <https://example.org/schema-propertyID/ada-monitoredPropertyTemplate-ada-defaultMonitoredProperties> ;
                            schema1:url "https://iolite-software.com/" ;
                            schema1:value "NMNH 111312/444" ] ;
                    schema1:inDefinedTermSet "https://vocab.onegeochemistry.org/techniques" ;
                    schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
                    schema1:termCode "xenon" ] ;
            ada:monitoredPropertyColumns [ a schema1:PropertyValueSpecification ;
                    schema1:defaultValue "Water by difference included in x-ray matrix corrections for improved accuracy on hydrated glasses; offline multi-standard blank correction; offline standards-based normalization" ;
                    schema1:description "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows" ;
                    schema1:inDefinedTermSet [ a schema1:CreativeWork ;
                            schema1:description "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows" ;
                            schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
                            schema1:url "https://iolite-software.com/" ] ;
                    schema1:maxValue 200 ;
                    schema1:minValue 1 ;
                    schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
                    schema1:propertyID [ a schema1:DefinedTerm ;
                            schema1:identifier [ a schema1:PropertyValue ;
                                    schema1:url "https://iolite-software.com/" ;
                                    schema1:value "NMNH 111312/444" ] ;
                            schema1:inDefinedTermSet "https://vocab.onegeochemistry.org/techniques" ;
                            schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
                            schema1:termCode "xenon" ] ;
                    schema1:readonlyValue true ;
                    schema1:unitText "kV" ;
                    schema1:valueName "monitoredProperty" ;
                    schema1:valuePattern "synthetic schema:valuePattern" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:description "Why this property is monitored: Target | Interference monitor | Internal standard | Phase monitor | Mass-bias monitor. Several values where one monitored property serves more than one purpose. amds-ldeo/tapp#23." ;
                    schema1:name "Monitored Property Role" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "monitoredPropertyRole" ;
                    ada:dataType "string" ] ] ;
    ada:reportedPropertyTemplate [ ada:defaultReportedProperties [ a schema1:DefinedTerm ;
                    schema1:identifier [ a schema1:PropertyValue ;
                            schema1:propertyID <https://example.org/schema-propertyID/ada-reportedPropertyTemplate-ada-defaultReportedProperties-0> ;
                            schema1:url "https://iolite-software.com/" ;
                            schema1:value "NMNH 111312/444" ] ;
                    schema1:inDefinedTermSet "https://vocab.onegeochemistry.org/techniques" ;
                    schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
                    schema1:termCode "xenon" ] ;
            ada:reportedPropertyColumns [ a schema1:PropertyValueSpecification ;
                    schema1:defaultValue "Water by difference included in x-ray matrix corrections for improved accuracy on hydrated glasses; offline multi-standard blank correction; offline standards-based normalization" ;
                    schema1:description "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows" ;
                    schema1:inDefinedTermSet [ a schema1:CreativeWork ;
                            schema1:description "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows" ;
                            schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
                            schema1:url "https://iolite-software.com/" ] ;
                    schema1:maxValue 200 ;
                    schema1:minValue 1 ;
                    schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
                    schema1:propertyID [ a schema1:DefinedTerm ;
                            schema1:identifier [ a schema1:PropertyValue ;
                                    schema1:url "https://iolite-software.com/" ;
                                    schema1:value "NMNH 111312/444" ] ;
                            schema1:inDefinedTermSet "https://vocab.onegeochemistry.org/techniques" ;
                            schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
                            schema1:termCode "xenon" ] ;
                    schema1:readonlyValue true ;
                    schema1:unitText "kV" ;
                    schema1:valueName "reportedProperty" ;
                    schema1:valuePattern "synthetic schema:valuePattern" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ] ;
    ada:standardTemplate [ ada:defaultStandards [ ],
                [ ],
                [ ],
                [ ],
                [ ] ;
            ada:standardColumns [ a schema1:PropertyValueSpecification ;
                    schema1:description "Citation for the accepted values used for this standard." ;
                    schema1:name "Reference Value Source" ;
                    schema1:valueName "referenceValueSource" ;
                    ada:dataType "string" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:description "Registered identifier for the specific material, where one exists." ;
                    schema1:name "Reference Material Identifier" ;
                    schema1:valueName "referenceMaterialIdentifier" ;
                    ada:dataType "string" ;
                    ada:tier "R" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:description "The accepted value itself, for the reported property this row is about. Delivered in tapp 2a96259. NOT populated on the rows below, for two reasons recorded in this template's description: the workbook types it \"Numeric + unit\" and a row is a flat object of scalar cells, so there is nowhere per-cell to state the unit (asked for as amds-ldeo/tapp#25); and the rows here are one per standard rather than one per (standard, reported property) pair, because no reportedProperty key column is declared yet." ;
                    schema1:name "Reference Value" ;
                    schema1:valueName "referenceValue" ;
                    ada:dataType "number" ;
                    ada:tier "R" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:description "The standard named in this row. One row per standard; what each one calibrates is the assignment table, which is not built yet (tapp#22)." ;
                    schema1:name "Reference Material" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "standard" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:description "The standard's OWN material -- its matrix, not a target material of the procedure." ;
                    schema1:name "Reference Material Type" ;
                    schema1:valueName "referenceMaterialType" ;
                    ada:dataType "string" ;
                    ada:tier "R" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:description "The uncertainty on the accepted value. Same two reasons as referenceValue: no per-cell unit (amds-ldeo/tapp#25) and no reportedProperty key column yet." ;
                    schema1:name "Reference Value Uncertainty" ;
                    schema1:valueName "referenceValueUncertainty" ;
                    ada:dataType "number" ;
                    ada:tier "R" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:description "What the uncertainty means -- 1s, 2s, 2SE, a 95% confidence interval, or expanded with k=2. Unitless, so this one is complete as it stands." ;
                    schema1:name "Reference Value Uncertainty Basis" ;
                    schema1:valueName "referenceValueUncertaintyBasis" ;
                    ada:dataType "string" ;
                    ada:tier "R" ] ] ;
    ada:targetSpeciesTemplate [ ada:defaultTargetSpecies [ a schema1:DefinedTerm ;
                    schema1:inDefinedTermSet "https://w3id.org/ada/vocab/analyte" ;
                    schema1:name "Al2O3" ;
                    schema1:termCode "Al2O3" ],
                [ a schema1:DefinedTerm ;
                    schema1:inDefinedTermSet "https://w3id.org/ada/vocab/analyte" ;
                    schema1:name "Cr2O3" ;
                    schema1:termCode "Cr2O3" ],
                [ a schema1:DefinedTerm ;
                    schema1:inDefinedTermSet "https://w3id.org/ada/vocab/analyte" ;
                    schema1:name "TiO2" ;
                    schema1:termCode "TiO2" ],
                "SiO2" ;
            ada:targetSpeciesColumns [ a schema1:PropertyValueSpecification ;
                    schema1:defaultValue "Water by difference included in x-ray matrix corrections for improved accuracy on hydrated glasses; offline multi-standard blank correction; offline standards-based normalization" ;
                    schema1:description "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows" ;
                    schema1:inDefinedTermSet [ a schema1:CreativeWork ;
                            schema1:description "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows" ;
                            schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
                            schema1:url "https://iolite-software.com/" ] ;
                    schema1:maxValue 200 ;
                    schema1:minValue 1 ;
                    schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
                    schema1:propertyID [ a schema1:DefinedTerm ;
                            schema1:identifier [ a schema1:PropertyValue ;
                                    schema1:url "https://iolite-software.com/" ;
                                    schema1:value "NMNH 111312/444" ] ;
                            schema1:inDefinedTermSet "https://vocab.onegeochemistry.org/techniques" ;
                            schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
                            schema1:termCode "xenon" ] ;
                    schema1:readonlyValue true ;
                    schema1:unitText "kV" ;
                    schema1:valueName "targetSpecies" ;
                    schema1:valuePattern "synthetic schema:valuePattern" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:inDefinedTermSet <https://vocab.onegeochemistry.org/epma/diffracting-crystals> ;
                    schema1:name "Diffracting Crystal" ;
                    schema1:valueName "diffractingCrystal" ;
                    schema1:valueRequired true ;
                    ada:dataType "string" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:inDefinedTermSet [ a schema1:DefinedTermSet ;
                            schema1:hasDefinedTerm [ a schema1:DefinedTerm ;
                                    schema1:name "Other" ;
                                    schema1:termCode "Other" ],
                                [ a schema1:DefinedTerm ;
                                    schema1:name "P-10" ;
                                    schema1:termCode "P-10" ],
                                [ a schema1:DefinedTerm ;
                                    schema1:name "SDD" ;
                                    schema1:termCode "SDD" ],
                                [ a schema1:DefinedTerm ;
                                    schema1:name "Si(Li)" ;
                                    schema1:termCode "Si(Li)" ],
                                [ a schema1:DefinedTerm ;
                                    schema1:name "xenon" ;
                                    schema1:termCode "xenon" ] ;
                            schema1:name "Detector Type vocabulary" ] ;
                    schema1:name "Detector Type" ;
                    schema1:valueName "detectorType" ;
                    schema1:valueRequired false ;
                    ada:dataType "string" ;
                    ada:tier "R" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:maxValue 200 ;
                    schema1:minValue 1 ;
                    schema1:name "Beam Current (nA)" ;
                    schema1:unitText "nA" ;
                    schema1:valueName "beamCurrent" ;
                    schema1:valueRequired true ;
                    ada:dataType "number" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:name "Sequence" ;
                    schema1:valueName "sequence" ;
                    schema1:valueRequired false ;
                    ada:dataType "integer" ;
                    ada:tier "R" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:name "Spectrometer" ;
                    schema1:valueName "spectrometer" ;
                    schema1:valueRequired false ;
                    ada:dataType "string" ;
                    ada:tier "R" ] ] .

<https://example.org/DefinedTerm/schema-instrument-7> a schema1:DefinedTerm ;
    schema1:additionalType <https://www.wikidata.org/entity/Q2356542> ;
    schema1:citation [ a prov:Plan ;
            schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
            schema1:url "https://iolite-software.com/" ] ;
    schema1:description "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows" ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID "Smithsonian catalog" ;
            schema1:value "NMNH 111312/444" ] ;
    schema1:inDefinedTermSet <https://vocab.onegeochemistry.org/epma/beam-damage-methods> ;
    schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
    schema1:termCode "xenon" ;
    ada:reagentRole "primaryStandard" .

<https://example.org/MonetaryGrant/schema-funding-0> a schema1:MonetaryGrant ;
    schema1:description "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows" ;
    schema1:funder <https://example.org/Organization/schema-funding-0-schema-funder> ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://example.org/schema-propertyID/schema-funding-0-schema-identifier-schema-propertyID> ;
            schema1:url "https://iolite-software.com/" ;
            schema1:value "NMNH 111312/444" ] ;
    schema1:name "CU routine tephra glass version 1.0 with 6nA" .

<https://example.org/Organization/schema-creator-schema-affiliation> a schema1:Organization ;
    schema1:additionalType ada:EPMAInstrument,
        <https://www.wikidata.org/entity/Q3099911> ;
    schema1:alternateName "synthetic schema:alternateName" ;
    schema1:description "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows" ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://example.org/schema-propertyID/schema-creator-schema-affiliation-schema-identifier-schema-p> ;
            schema1:url "https://iolite-software.com/" ;
            schema1:value "NMNH 111312/444" ] ;
    schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
    schema1:sameAs <https://example.org/schema-sameAs-0/schema-creator-schema-affiliation-schema-sameAs-0> .

<https://example.org/Organization/schema-funding-0-schema-funder> a schema1:Organization ;
    schema1:affiliation <https://example.org/Organization/schema-funding-0-schema-funder-schema-affiliation> ;
    schema1:alternateName "synthetic schema:alternateName" ;
    schema1:contactPoint [ a schema1:ContactPoint ;
            schema1:email "metadata@example.org" ] ;
    schema1:description "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows" ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://example.org/schema-propertyID/schema-funding-0-schema-funder-schema-identifier-schema-prop> ;
            schema1:url "https://iolite-software.com/" ;
            schema1:value "NMNH 111312/444" ] ;
    schema1:name "Deutsche Forschungsgemeinschaft (DFG)" ;
    schema1:sameAs <https://example.org/schema-sameAs-0/schema-funding-0-schema-funder-schema-sameAs-0> .

<https://example.org/Organization/schema-funding-0-schema-funder-schema-affiliation> a schema1:Organization ;
    schema1:additionalType ada:EPMAInstrument,
        <https://www.wikidata.org/entity/Q3099911> ;
    schema1:alternateName "synthetic schema:alternateName" ;
    schema1:description "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows" ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID "synthetic schema:propertyID" ;
            schema1:url "https://iolite-software.com/" ;
            schema1:value "NMNH 111312/444" ] ;
    schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
    schema1:sameAs <https://example.org/schema-sameAs-0/schema-funding-0-schema-funder-schema-affiliation-schema-sam> .

<https://example.org/Person/schema-creator> a schema1:Person ;
    schema1:affiliation <https://example.org/Organization/schema-creator-schema-affiliation> ;
    schema1:alternateName "synthetic schema:alternateName" ;
    schema1:contactPoint [ a schema1:ContactPoint ;
            schema1:email "metadata@example.org" ] ;
    schema1:description "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows" ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://example.org/schema-propertyID/schema-creator-schema-identifier-schema-propertyID> ;
            schema1:url "https://iolite-software.com/" ;
            schema1:value "NMNH 111312/444" ] ;
    schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
    schema1:sameAs <https://example.org/schema-sameAs-0/schema-creator-schema-sameAs-0> .

<https://example.org/SoftwareApplication/schema-instrument-1> a schema1:SoftwareApplication ;
    schema1:additionalType <https://www.wikidata.org/entity/Q7397> ;
    schema1:description "4 WDS spectrometers: #1 PET/xenon, #2 RAP/P-10, #3 LIF/xenon, #4 TAP/P-10; flow detectors with polypropylene windows" ;
    schema1:name "CU routine tephra glass version 1.0 with 6nA" ;
    schema1:url "https://iolite-software.com/" ;
    schema1:version "1.0.6" ;
    ada:toolRole "acquisition" .

<https://example.org/concord-glass-v1-0-6/instrument/instrument> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://manual.nexusformat.org/classes/base_classes/NXinstrument.html>,
        <https://www.wikidata.org/entity/Q3099911> ;
    schema1:hasPart <https://example.org/concord-glass-v1-0-6/instrument/instrument/part/ICPMS>,
        <https://example.org/concord-glass-v1-0-6/instrument/instrument/part/Laser-Ablation-System> ;
    schema1:name "ESI imageGEO193 laser + Thermo Fischer iCAP Q ICP-MS" .

<https://example.org/concord-glass-v1-0-6/instrument/instrument/part/ICPMS> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "ICPMS" ;
    schema1:description "Single-quadrupole ICP-MS" ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "Thermo Fisher Scientific" ] ;
    schema1:name "Thermo Fischer iCAP Q" .

<https://example.org/concord-glass-v1-0-6/instrument/instrument/part/Laser-Ablation-System> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "Laser Ablation System" ;
    schema1:description "193 nm ArF excimer laser ablation system" ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "Elemental Scientific Lasers (ESI)" ] ;
    schema1:name "ESI imageGEO193" .

<https://vocab.onegeochemistry.org/epma/beam-damage-methods> schema1:name "CU routine tephra glass version 1.0 with 6nA" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: Technique-Aligned Protocol Profile (TAPP) Definition v3
description: "A registered Technique-Aligned Protocol Profile (TAPP) definition modeled
  as a PLAN \u2014 prov:Plan / bios:LabProtocol, also schema:Action and schema:HowTo.
  It is a reusable procedure that prescribes an analysis; the analysis OCCURRENCE
  is the prov:Activity in geochemProduct's prov:wasGeneratedBy, which links this plan
  with schema:actionProcess '{\"@id\": ...}' (or, when the analysis records its own
  workflow, with schema:isBasedOn on that workflow). schema:HowTo is what makes it
  a valid value of schema:actionProcess. The instruments, computational tools and
  reagents the plan prescribes are all items of schema:instrument, told apart by their
  Wikidata kind term, exactly as on the analysis event. The TAPP identity (name, technique,
  instrument, location) lives at the top level. The standard workflow is encoded in
  schema:actionProcess as a schema:HowTo containing an ordered sequence of schema:Action
  + schema:HowToStep steps (sample preparation, calibration, acquisition, data processing,
  quality control). Each workflow step carries its own parameters, instruments, tools
  and reagents. TAPP-level parameters that apply across all steps remain at the top
  level in schema:additionalProperty. Integrates Bioschemas vocabulary for the protocol,
  and dqv:hasQualityMeasurement for quality metrics."
type: object
properties:
  '@context':
    type: object
    description: JSON-LD context declaring the namespace prefixes used in a method
      definition. Required for the document to be a valid JSON-LD instance. Bound
      prefixes must include schema (always), cdi (DDI-CDI), and ada (ADA vocabulary).
      Additional prefixes (bios, dqv, prov, skos) are recommended when those vocabularies
      are used in the body of the definition.
    properties:
      schema:
        const: http://schema.org/
      ada:
        const: https://ada.astromat.org/metadata/
      cdi:
        const: http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/
      bios:
        const: https://bioschemas.org/
      dqv:
        const: http://www.w3.org/ns/dqv#
      prov:
        const: http://www.w3.org/ns/prov#
      skos:
        const: http://www.w3.org/2004/02/skos/core#
    required:
    - schema
    - ada
    - cdi
  '@id':
    type: string
    description: Persistent URI for this TAPP definition in the registry.
  '@type':
    type: array
    items:
      type: string
    minItems: 5
    allOf:
    - contains:
        const: prov:Plan
    - contains:
        const: schema:Action
    - contains:
        const: ada:TAPPDefinition
    - contains:
        const: bios:LabProtocol
    - contains:
        const: schema:HowTo
    description: "Must include prov:Plan, schema:Action, ada:TAPPDefinition, bios:LabProtocol
      and schema:HowTo. The TAPP is a PLAN (prov:Plan / bios:LabProtocol) \u2014 a
      reusable procedure description that prescribes the analysis, NOT the analysis
      occurrence (that is the prov:Activity in geochemProduct's prov:wasGeneratedBy,
      which links this plan with schema:actionProcess). schema:HowTo is required because
      schema:actionProcess ranges over HowTo, so a bare {\"@id\"} link to a TAPP is
      a link to a HowTo. A node that is both an Action and a HowTo is allowed by schema.org.\ncdi:Activity
      was dropped on 2026-11-11: no TAPP carries any DDI-CDI process property (step
      links, parameters, sequence or names), so the type promised structure a DDI-CDI
      consumer would not find, and in DDI-CDI it is the class of the RUN, not of a
      plan. It is still accepted, as any further type is, but nothing requires or
      emits it."
  schema:name:
    type: string
    title: Method Name
    description: Short descriptive name with version (e.g. "JEOL-8530F WDS Major Element
      Glass v2.1").
    x-jsonld-id: http://schema.org/name
  schema:identifier:
    description: DOI or other persistent ID for this method definition.
    anyOf:
    - type: string
    - $ref: https://raw.githubusercontent.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks/refs/tags/snapshot-2026-12-16/_sources/schemaorgProperties/identifier/schema.yaml
    x-jsonld-id: http://schema.org/identifier
  schema:description:
    type: string
    description: Human-readable summary of the method, may be auto-generated from
      constant parameters at registration time.
    x-jsonld-id: http://schema.org/description
  schema:version:
    type: string
    description: Semantic version string (e.g. "2.1.0").
    x-jsonld-id: http://schema.org/version
  schema:datePublished:
    title: Method Start Date
    type: string
    description: ISO 8601 date when this method configuration was first used.
    anyOf:
    - pattern: ^\d{4}-\d{2}-\d{2}$
    - pattern: '^(missing|no value available: .+)$'
    x-jsonld-id: http://schema.org/datePublished
  schema:dateModified:
    type: string
    description: ISO 8601 date of last update to this definition.
    x-jsonld-id: http://schema.org/dateModified
  schema:additionalType:
    description: 'Further classification of the activity type (e.g. schema:CreateAction
      for a production method). A CURIE may also be written as a JSON-LD IRI reference,
      which is what CDIF''s schemaorgProperties/additionalProperty SHACL asks for.
      This was the last of the eight sites in #77 still rejecting the @id form --
      with it widened, the conversion probe goes from 344/345 to 345/345.'
    type: array
    items:
      $ref: https://raw.githubusercontent.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks/refs/tags/snapshot-2026-12-16/_sources/cdifDataType/cdifConceptOrTermOrString/schema.yaml
    x-jsonld-id: http://schema.org/additionalType
  schema:measurementTechnique:
    title: Technique
    description: The analytical technique this method implements. Must be a DefinedTerm
      from a controlled vocabulary of techniques.
    type: array
    items:
      $ref: https://raw.githubusercontent.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks/refs/tags/snapshot-2026-12-16/_sources/schemaorgProperties/definedTerm/schema.yaml
    x-jsonld-id: http://schema.org/measurementTechnique
  schema:object:
    description: Target material(s) this method is designed to analyse (e.g. silicate
      glass, olivine, spinel), modeled as DefinedTerm(s) or free text; and/or the
      sample(s) analysed, modeled as iSamples material-sample objects (the "Samples
      analyzed" shape carried over from geochemProduct).
    type: array
    items:
      anyOf:
      - $ref: '#/$defs/DefinedTerm'
      - type: string
      - type: object
        description: Samples analyzed
        properties:
          '@type':
            description: An analysed sample is a schema:Thing. The iSamples object-type
              IRI used to be required here as well; it moved to schema:additionalType
              on 2026-11-23, because it says what KIND of material the sample is --
              a classification -- where @type asserts identity. Typing a sample by
              that IRI is also what let the validator-driven example fill resolve
              this three-branch anyOf by satisfying the DefinedTerm branch instead,
              which typed 74 generated samples schema:DefinedTerm with nothing to
              name them.
            type: array
            items:
              type: string
            contains:
              const: schema:Thing
          schema:additionalType:
            description: 'What kind of material this sample is, as an iSamples object-type
              term. Pinned in the DUAL form -- the bare string OR a sealed {"@id":
              ...} reference -- per docs/ADDITIONALTYPE_POLICY.md clause 1, and identically
              to the record-side shape in geochemBaseProfile.'
            type: array
            items:
              $ref: https://raw.githubusercontent.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks/refs/tags/snapshot-2026-12-16/_sources/cdifDataType/cdifConceptOrTermOrString/schema.yaml
            allOf:
            - contains:
                anyOf:
                - const: https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample
                - type: object
                  required:
                  - '@id'
                  properties:
                    '@id':
                      const: https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample
            x-jsonld-id: http://schema.org/additionalType
          schema:identifier:
            type: array
            items:
              type: string
            x-jsonld-id: http://schema.org/identifier
          schema:name:
            description: Sample name/identifier as used in the lab.
            type: string
            x-jsonld-id: http://schema.org/name
          schema:additionalProperty:
            description: Per-sample PropertyValue entries (e.g. analysis location);
              technique profiles constrain these.
            type: array
            items:
              type: object
            x-jsonld-id: http://schema.org/additionalProperty
    x-jsonld-id: http://schema.org/object
  schema:instrument:
    description: 'The instruments, computational tools and reagents this method prescribes,
      as one array -- always an array, since a method commonly uses several (LA-ICP-MS
      = a laser ablation system plus the ICP-MS, and the acquisition and reduction
      software). Each item carries exactly one Wikidata kind term in schema:additionalType,
      and the kind pins its shape (see PlanResource): Q3099911 an instrument, Q7397
      a computational tool, Q2356542 a reagent or reference material. This is the
      same rule CDIF''s cdifProvActivity applies to the analysis event, so the plan
      and the run carry their resources key for key. Use schema:hasPart for instrument
      sub-components (spectrometers, detectors, ICP source, sample introduction system).
      Path-driven technique overlays select a specific item by schema:additionalType
      (an instrument), ada:toolRole (a tool) or ada:reagentRole (a reagent) and constrain
      its tree. Reagents specific to a single workflow step belong on that step instead.'
    type: array
    items:
      $ref: '#/$defs/PlanResource'
    x-jsonld-id: http://schema.org/instrument
  bios:computationalTool:
    description: 'Superseded: a computational tool is a schema:instrument item of
      the software kind (Wikidata Q7397). Move it there.'
    not: {}
    x-jsonld-id: https://bioschemas.org/computationalTool
  bios:reagent:
    description: 'Superseded: a reagent or reference material is a schema:instrument
      item of the reagent kind (Wikidata Q2356542). Move it there.'
    not: {}
    x-jsonld-id: https://bioschemas.org/reagent
  schema:location:
    title: Laboratory
    description: Laboratory where this method was developed. Optional; omit for methods
      that are instrument-generic.
    $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/laboratory/schema.yaml
    x-jsonld-id: http://schema.org/location
  schema:creator:
    title: Method Author
    description: 'Person or organisation who defined or is responsible for this method.

      The nested schema:description is OPTIONAL, and where present it records the
      PROVENANCE OF THIS DEFINITION -- how the TAPP definition itself came to be,
      as distinct from the method it describes. It is where a definition states that
      it was transcribed from a published protocol, derived from existing metadata
      records rather than authored by the laboratory, or produced automatically and
      reviewed by a person. A laboratory-authored TAPP needs nothing here; a draft
      assembled from other sources should not be mistaken for one, so it says so.
      The draft TAPP sidecars target it as the ''Procedure Author Description'' row.

      It sits on the creator rather than at the root deliberately: the claim is about
      who produced the definition and how, so it belongs with that agent, and a root-level
      property would invite a second copy. Note that the {''@id''} branch below is
      sealed, so a creator given as a bare reference cannot carry it -- a reference
      names an agent described elsewhere and makes no claim of its own.

      The property is DECLARED by the person and organization building blocks this
      anyOfs, where it is a plain optional string. The note is here rather than there
      because those two blocks are general-purpose CDIF blocks with five other consumers,
      and this meaning is specific to a TAPP definition.'
    anyOf:
    - $ref: https://raw.githubusercontent.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks/refs/tags/snapshot-2026-12-16/_sources/schemaorgProperties/person/schema.yaml
    - $ref: https://raw.githubusercontent.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks/refs/tags/snapshot-2026-12-16/_sources/schemaorgProperties/organization/schema.yaml
    - type: object
      required:
      - '@id'
      additionalProperties: false
      properties:
        '@id':
          type: string
    x-jsonld-id: http://schema.org/creator
  schema:actionProcess:
    description: The standard workflow for this method, expressed as a schema:HowTo
      containing an ordered sequence of workflow steps. Each step is a schema:Action
      + schema:HowToStep describing a distinct phase (sample preparation, calibration,
      acquisition, data processing, quality control). Steps carry their own parameters,
      instruments, tools, reagents, and sub-steps. Exactly one step must be the sample-preparation
      step -- see MethodWorkflowHowTo.
    $ref: '#/$defs/MethodWorkflowHowTo'
    x-jsonld-id: http://schema.org/actionProcess
  schema:additionalProperty:
    type: array
    description: Method-level Advanced-protocol parameters that apply across all workflow
      steps. Editable parameters are schema:PropertyValueSpecification entries (a
      default the analyst may override); read-only parameters are schema:PropertyValue
      entries carrying the fixed protocol value. Replaces the former ada:methodParameters.
      Technique TAPP profiles constrain the allowed entries via $refs to the parameterTemplates
      (specifications) and parameterValues (values) registries. Step-specific parameters
      should be placed on the appropriate workflow step instead.
    items:
      anyOf:
      - $ref: '#/$defs/MethodParameter'
      - $ref: '#/$defs/MethodParameterValue'
    x-jsonld-id: http://schema.org/additionalProperty
  ada:targetMaterialTemplate:
    title: Target Material Template
    description: 'Template for per-target-material parameters, a target material being
      a material type this procedure is designed to analyse (Silicate mineral, Silicate
      glass, Oxide, Sulfide, Carbonate, Phosphate, Metal or alloy). Declares the target-material
      domain and the columns that repeat over it.

      The domain is declared by the TAPP''s Target Material field, marked `defines:
      target material`; the fields keyed BY it are the electron-beam conditions (Beam
      Current, Beam Mode, Beam Diameter, Beam Raster Dimensions, Beam Damage Minimization),
      and Primary Calibration Standard Name is keyed `target material x target species`.

      Target materials are assumed present in any sample the procedure would analyse.
      The binding between a particular sampling unit and the material it hit is instance
      data, not procedure metadata, so it is recorded as a data-table column and NOT
      here -- this template carries only the kinds of material expected and the values
      that repeat over them.'
    type: object
    properties:
      ada:targetMaterialColumns:
        title: Target Material Columns
        type: array
        description: Columns of the per-target-material parameter table. Must include
          exactly one column with schema:valueName "targetMaterial" that identifies
          the material named in each row.
        minItems: 1
        items:
          $ref: '#/$defs/TargetMaterialColumn'
        contains:
          $ref: '#/$defs/TargetMaterialIdentifierColumn'
        maxContains: 1
        x-jsonld-id: https://ada.astromat.org/metadata/targetMaterialColumns
      ada:targetMaterialDeclaration:
        type: string
        description: 'The material types analysed, AS THE SOURCE STATES IT. Free text
          on purpose, and the counterpart of ada:targetSpeciesDeclaration: a submitter
          may name the materials as a list, or as prose that names none individually.
          ada:defaultTargetMaterials carries the members that could be recognised;
          this carries the statement they were recognised FROM, so a cell that parses
          only in part loses nothing.'
        x-jsonld-id: https://ada.astromat.org/metadata/targetMaterialDeclaration
      ada:defaultTargetMaterials:
        title: Default Target Materials
        type: array
        description: 'The material types this procedure targets by default - the ROWS
          of the per-material table, and the domain `defines: target material` enumerates.
          An entry is a bare string or a schema:DefinedTerm naming the material, or
          a row object binding that material to per-material values.

          A row object is keyed throughout by the schema:valueName of the columns
          declared in ada:targetMaterialColumns, and MUST carry the ''targetMaterial''
          key - the column that sibling description requires to identify the material
          named in each row.

          Column-level constraints stay on the column: schema:readonlyValue when a
          value is constant across every material, and schema:defaultValue when one
          default serves the whole column. Use a row only for values that differ between
          materials.'
        items:
          anyOf:
          - type: string
          - $ref: '#/$defs/DefinedTerm'
          - type: object
            title: Per-target-material row
            description: One row of the per-material table, keyed by column schema:valueName.
              null records a value that is deliberately absent for this material rather
              than merely unstated.
            required:
            - targetMaterial
            properties:
              targetMaterial:
                type: string
                description: The material type this row is for (e.g. "Silicate mineral"),
                  from the controlled list the TAPP's Target Material field offers,
                  optionally qualified in the same cell. The key is the schema:valueName
                  of the identifier column, which ada:targetMaterialColumns requires
                  exactly one of, so a row is keyed by column valueName throughout.
            additionalProperties:
              anyOf:
              - type:
                - string
                - number
                - integer
                - boolean
                - 'null'
              - type: array
                minItems: 1
                items:
                  type: string
        x-jsonld-id: https://ada.astromat.org/metadata/defaultTargetMaterials
    required:
    - ada:targetMaterialColumns
    x-jsonld-id: https://ada.astromat.org/metadata/targetMaterialTemplate
  ada:targetSpeciesTemplate:
    title: Target Species Template
    description: Template for per-target-species (element-specific) parameters. Defines
      the columns that appear in the species table, each with scope, datatype, and
      constraints. Target-species rows become schema:variableMeasured entries in metadata
      records. Typically associated with the acquisition workflow step.
    type: object
    properties:
      ada:targetSpeciesColumns:
        title: Target Species Columns
        type: array
        description: Columns of the per-target-species parameter table. Must include
          exactly one column with schema:valueName "targetSpecies" that identifies
          the analyzed constituent named in each row.
        minItems: 1
        items:
          $ref: '#/$defs/TargetSpeciesColumn'
        contains:
          $ref: '#/$defs/TargetSpeciesIdentifierColumn'
        maxContains: 1
        x-jsonld-id: https://ada.astromat.org/metadata/targetSpeciesColumns
      ada:targetSpeciesDeclaration:
        type: string
        description: 'What this procedure analyses, AS THE SOURCE STATES IT. Free
          text on purpose, and the counterpart of ada:collectorConfiguration on the
          instrument side: submitters write the target species as a list, as a list
          with a sentence attached ("Mn (55Mn), Fe (57Fe) ... Pb (207Pb) in seawater"),
          or as prose that names no species individually at all ("Major and trace
          elements, masses 23-75"). ada:defaultTargetSpecies below carries the members
          that could be recognised; this carries the statement they were recognised
          FROM, so a cell that parses only in part loses nothing. Present whenever
          the declaration said more than the parsed rows record.'
        x-jsonld-id: https://ada.astromat.org/metadata/targetSpeciesDeclaration
      ada:defaultTargetSpecies:
        title: Default Target Species
        type: array
        description: "The target species (analyzed constituents) this method targets
          by default \u2014 the ROWS of the per-species table. An entry is a bare
          string or a schema:DefinedTerm naming the species, or a row object binding
          that species to per-species values.\nA row object is keyed throughout by
          the schema:valueName of the columns declared in ada:targetSpeciesColumns,
          and MUST carry the 'targetSpecies' key - the column that sibling description
          requires to identify the constituent named in each row.\nWhich values belong
          here follows the TAPP's Analysis-Level Tier. A column marked Read-Only is
          fixed by the procedure, so its value belongs on the row. A column marked
          Editable takes a starting value here that an analysis may override; the
          value actually used is reported per result, as a column of the data table,
          and surfaces as schema:variableMeasured on the data product. Values that
          vary per result and are not defaulted do not belong here at all.\nColumn-level
          constraints stay on the column: schema:readonlyValue when a value is constant
          across every target species, and schema:defaultValue when one default serves
          the whole column. Use a row only for values that differ between target species."
        items:
          anyOf:
          - type: string
          - $ref: '#/$defs/DefinedTerm'
          - type: object
            title: Per-species row
            description: One row of the per-species table, keyed by column schema:valueName.
              null records a value that is deliberately absent for this species rather
              than merely unstated.
            required:
            - targetSpecies
            properties:
              targetSpecies:
                type: string
                description: 'The analyzed constituent this row is for (e.g. "SiO2").
                  The key is the schema:valueName of the identifier column, which
                  ada:targetSpeciesColumns requires exactly one of, so a row is keyed
                  by column valueName throughout.

                  This key was ''analyte'' until 2026-09-25. The rename moved the
                  COLUMN''s schema:valueName const to ''targetSpecies'' but left the
                  row half behind, so a row object could satisfy neither half: keyed
                  ''analyte'' it contradicted its own column, keyed ''targetSpecies''
                  it failed this required. Nothing upstream caught it because every
                  tappDefinition example lists bare strings here and so never exercises
                  this branch; it surfaced against the 46 stored ADA method definitions,
                  which do use row objects.'
            additionalProperties:
              anyOf:
              - type:
                - string
                - number
                - integer
                - boolean
                - 'null'
              - type: array
                minItems: 1
                items:
                  type: string
        x-jsonld-id: https://ada.astromat.org/metadata/defaultTargetSpecies
    required:
    - ada:targetSpeciesColumns
    x-jsonld-id: https://ada.astromat.org/metadata/targetSpeciesTemplate
  ada:monitoredPropertyTemplate:
    title: Monitored Property Template
    description: Template for per-monitored-property parameters, a monitored property
      being an instrument selection position (a mass, a Faraday cup, an energy-loss
      edge, an X-ray line). Declares the monitored-property domain and the columns
      that repeat over it. The domain is declared by different fields per technique
      -- Monitored Isotopes for ICP-MS, Collector Configuration for MC-ICP-MS, EELS
      Edges for TEM.
    type: object
    properties:
      ada:monitoredPropertyColumns:
        title: Monitored Property Columns
        type: array
        description: 'Columns of the per-monitored-property table. Must include exactly
          one column with schema:valueName "monitoredProperty" identifying the selection
          position named in each row. ("channel" was that name before the 2026-09
          rename.)

          A ''collector'' column is the optional one worth knowing about: it maps
          each monitored property to the collector that carries it. That mapping is
          procedure CONFIGURATION, not instrument hardware -- the same array can be
          wired differently by another procedure, and an analysis may override it
          -- which is why it belongs here on the method definition and not on schema:instrument.
          The collectors themselves are hardware and live there, in hasPart[Collector].ada:collectors;
          this column''s values are their schema:name.'
        minItems: 1
        items:
          $ref: '#/$defs/MonitoredPropertyColumn'
        contains:
          $ref: '#/$defs/MonitoredPropertyIdentifierColumn'
        maxContains: 1
        x-jsonld-id: https://ada.astromat.org/metadata/monitoredPropertyColumns
      ada:defaultMonitoredProperties:
        title: Default Monitored Properties
        type: array
        description: "The monitored properties this procedure defines by default \u2014
          the ROWS of the table. An entry is a bare string or a schema:DefinedTerm
          naming the property, or a ROW OBJECT keyed by the schema:valueName of the
          columns above, which is what carries the mapping:\n\n  {\"monitoredProperty\":
          \"\u2078\u2074Sr\", \"targetSpecies\": \"Sr\", \"collector\": \"L2\"}\n\ntargetSpecies
          is OPTIONAL and its absence is meaningful, not missing data. A procedure
          routinely monitors masses that determine no target species -- interference
          monitors, gas background monitors -- and those rows are orphans by design:
          \u2078\xB3Kr, \xB9\u2076\u2077Er\xB2\u207A and \xB9\u2077\xB3Yb\xB2\u207A
          in the Zhang 2022 Rb-Sr procedure are monitored and corrected for, never
          determined."
        items:
          anyOf:
          - type: string
          - $ref: '#/$defs/DefinedTerm'
          - type: object
            title: Per-monitored-property row
            description: One row of the table, keyed by column schema:valueName.
            required:
            - monitoredProperty
            properties:
              monitoredProperty:
                description: "The selection position measured, e.g. '\u2078\u2074Sr'.
                  Becomes a schema:variableMeasured entry on the data product."
                type: string
              targetSpecies:
                description: The species this property helps determine, when it determines
                  one. Absent for a monitor.
                type: string
              collector:
                description: "schema:name of the collector carrying this property,
                  matching an entry in schema:instrument\u2026hasPart[Collector].ada:collectors."
                type: string
            additionalProperties:
              anyOf:
              - type:
                - string
                - number
                - integer
                - boolean
                - 'null'
              - type: array
                minItems: 1
                items:
                  type: string
        x-jsonld-id: https://ada.astromat.org/metadata/defaultMonitoredProperties
    required:
    - ada:monitoredPropertyColumns
    x-jsonld-id: https://ada.astromat.org/metadata/monitoredPropertyTemplate
  ada:reportedPropertyTemplate:
    title: Reported Property Template
    description: 'Template for the variables this procedure REPORTS and their units,
      as distinct from ada:targetSpeciesTemplate which records what was acquired.
      Declares the reported-property domain and the columns that repeat over it. It
      also states the procedure''s scope boundary: a derived quantity inside this
      list is in scope, anything beyond it belongs to a separate, coupled procedure.'
    type: object
    properties:
      ada:reportedPropertyColumns:
        title: Reported Property Columns
        type: array
        description: Columns of the reported-property table. Must include exactly
          one column with schema:valueName "reportedProperty" identifying the reported
          variable named in each row.
        minItems: 1
        items:
          $ref: '#/$defs/ReportedPropertyColumn'
        contains:
          $ref: '#/$defs/ReportedPropertyIdentifierColumn'
        maxContains: 1
        x-jsonld-id: https://ada.astromat.org/metadata/reportedPropertyColumns
      ada:reportedPropertyDeclaration:
        type: string
        description: 'The reported variables and their units, AS THE SOURCE STATES
          IT. Free text on purpose, and the counterpart of ada:targetSpeciesDeclaration.
          The workbook cell is one transcribed statement -- a list of properties followed,
          after a dash, by the units, the scale, the table it is reported in, or the
          file format. ada:defaultReportedProperties carries the property names that
          could be recognised; this carries the statement they were recognised FROM,
          so the units survive. Measured 2026-11-02 over the 143 distinct cells in
          the corpus: 78 carry such a tail, holding units ("per mille relative to
          NIST SRM984"), citations ("Tables 2 and 3") and formats ("32-bit floating
          point .tiff"). Parsing to rows alone would have dropped every one of them,
          out of a field named "Reported Variables and Units".'
        x-jsonld-id: https://ada.astromat.org/metadata/reportedPropertyDeclaration
      ada:defaultReportedProperties:
        title: Default Reported Properties
        type: array
        description: "The reported properties this procedure defines by default \u2014
          the ROWS of the reported- property table. An entry is a bare string or a
          schema:DefinedTerm naming the property, or a ROW OBJECT keyed by the schema:valueName
          of the columns declared in ada:reportedPropertyColumns, which MUST carry
          the 'reportedProperty' key.\nThe row-object branch was absent here for the
          same reason it was absent from ada:defaultStandards, and it was unsatisfiable
          in the same way -- see that property's description for the measurement and
          the allOf-intersection argument."
        items:
          anyOf:
          - type: string
          - $ref: '#/$defs/DefinedTerm'
          - type: object
            title: Per-reported-property row
            description: One row of the reported-property table, keyed by column schema:valueName.
            required:
            - reportedProperty
            properties:
              reportedProperty:
                type: string
                description: The property reported in this row. Becomes a schema:variableMeasured
                  entry on the data product.
        x-jsonld-id: https://ada.astromat.org/metadata/defaultReportedProperties
    required:
    - ada:reportedPropertyColumns
    x-jsonld-id: https://ada.astromat.org/metadata/reportedPropertyTemplate
  ada:standardTemplate:
    title: Standard Template
    description: 'Template for the standards this procedure calibrates against, and
      the columns that repeat over them. THIS TABLE IDENTIFIES THE STANDARDS. What
      each one calibrates is a separate table, because one table cannot do both jobs:
      a standard calibrates several target species (one natural kaersutite standard
      calibrates Si, Fe and Mg) and the SAME material takes different roles for different
      phases (San Carlos olivine is a primary calibration standard for one phase and
      a secondary for another). So the role belongs to the ASSIGNMENT, not to the
      standard, and the assignment table is keyed `target material x target species`.
      Settled with Ruolin on https://github.com/amds-ldeo/tapp/issues/22 (2026-11-19/20);
      the assignment table is not built here yet. That clause used to say its rows
      awaited TAPP workbook fields -- they arrived in tapp `2a96259` and are in all
      12 composition tables, so what is left is this repo''s work, not a delivery.

      Rows here are standard-by-target PAIRS rather than one row per standard, which
      is why the identifier column is deliberately not unique per row: a standard
      has one accepted value per reported property, so the workbook keys this table
      as the cross-product `standard x reported property`.

      An earlier version of this description named `ada:standardizationType` as the
      property that said which domain a row''s target was in. NO SUCH PROPERTY HAS
      EVER BEEN DECLARED, here or anywhere else in the repo (measured 2026-11-22:
      one occurrence, in this description, plus its copy in the generated tappDefinitionSchema.json).
      It is gone rather than declared because the agreed split removes the question
      it answered -- the target is not a free choice of domain any more, it is the
      assignment table''s key.

      A CALIBRATION STANDARD IS NOT A REAGENT, and the rows of this table are its
      own entities (Stephen, 2026-11-01). The two carry different metadata because
      different things can go wrong with them: a reagent is described by purity, lot
      number, expiration and the contamination it contributes, tracked through method
      blanks, while a calibration standard is described by its CERTIFIED VALUES, the
      uncertainties on those values, its traceability chain (NIST SRM to SI units),
      its source or manufacturer, and preparation details such as dilution factors.
      Bioschemas'' reagentUsed ranges -- BioChemEntity, MolecularEntity, ChemicalSubstance,
      DefinedTerm -- are oriented toward biological and chemical substances, not reference
      materials with certified compositions, so flattening a standard into bios:reagent
      loses exactly the metrological traceability an analytical provenance record
      exists to carry.

      THE CERTIFIED-VALUE COLUMNS HAVE ARRIVED, and they are keyed as this description
      predicted. Until 2026-12-17 the paragraph here read "Known gap, still open ...
      the column is not added yet": the table carried the citation for a standard''s
      accepted values and the precision and accuracy MEASURED against it, but nothing
      for the value itself, so it said where to look a value up without letting anyone
      recompute an accuracy figure. Ruolin delivered `Reference Value`, `Reference
      Value Uncertainty` and `Reference Value Uncertainty Basis` in tapp `2a96259`,
      all three keyed `standard x reported property` -- the key this table already
      had -- and they are now placed on `ada:standardColumns` by 84 sidecar rows across
      the 12 composition tables.

      ONE HALF OF THE GAP IS STILL OPEN, and it is not a missing generator call. Both
      value columns are typed `Numeric + unit / Text`, which `build_tapp.unit()` resolves
      to UNIT_UNNAMED -- "dimensioned, unit not fixed here" -- whose documented handling
      is to REQUIRE schema:unitText on the value side. That mechanism does not transfer
      to a keyed table: a row is a flat object of scalar cells (`{standard: ..., referenceValue:
      0.52}`), so there is no value-side object to require a unit on, and a const
      on the column would be wrong because rows span reported properties with different
      units -- wt% for SiO2, ppm for Pb. Measured 2026-12-17: 0 of 219 generated keyed-table
      column defs carry schema:unitText, against 70 of 256 parameter defs. So a certified
      value currently arrives UNITLESS, and the accuracy figure still cannot be recomputed
      from it. Closing it needs a sibling unit column in the workbook, not a change
      here; do not "fix" it by pinning a unit const on the column. Asked for as https://github.com/amds-ldeo/tapp/issues/25,
      which also records the three alternatives ruled out, so they do not get re-derived:
      carrying the unit in this schema (nowhere to put it), parsing it out of the
      reported-property name (free text, and absent in `Mg#`), and making the cell
      an object (changes the row contract for all five keyed-table families to solve
      what one column solves).

      A SECOND GAP IS DECIDED BUT NOT YET BUILT: this table has no column for the
      reported property a row is about. The paragraph below says rows are standard-by-reported-property
      PAIRS, and that is what the workbook keys -- but the only key column declared
      is `standard`, so the pair''s other half is recorded nowhere and a certified
      value is unanchored even once it has a unit. The column to add is the EXISTING
      `#/$defs/ReportedPropertyIdentifierColumn` (`schema:valueName` const `reportedProperty`),
      not a new shape; it is deliberately not required yet, because the 12 generated
      tables have no such column and requiring it would fail them all. Stephen ruled
      on 2026-12-17 that it lands with the assignment table rather than alone.

      THIS TEMPLATE IS NOW EXERCISED, and the rule that got it there still stands.
      It was built unexercised -- measured 2026-11-22 at 0 sidecar rows, 0 examples
      and 0 counterexamples, so no gate in this repo could see a change to any of
      it -- and the standing requirement was that anything added here arrive with
      an example that exercises it and a counterexample that fails without it. Measured
      2026-12-17: 84 sidecar rows, 57 examples and 3 counterexamples. Hold new additions
      to the same rule; a column added without both is a column no gate can see go
      wrong.'
    type: object
    properties:
      ada:standardColumns:
        title: Standard Columns
        type: array
        description: Columns of the standards table. Must include exactly one column
          with schema:valueName "standard" identifying the standard named in each
          row.
        minItems: 1
        items:
          $ref: '#/$defs/StandardColumn'
        contains:
          $ref: '#/$defs/StandardIdentifierColumn'
        maxContains: 1
        x-jsonld-id: https://ada.astromat.org/metadata/standardColumns
      ada:defaultStandards:
        title: Default Standards
        type: array
        description: "The standards this procedure uses by default -- the ROWS of
          the standards table. An entry is a bare string or a schema:DefinedTerm naming
          the standard, or a ROW OBJECT keyed by the schema:valueName of the columns
          declared in ada:standardColumns, which is what carries the per-standard
          facts:\n\n  {\"standard\": \"USGS BHVO-2\", \"referenceMaterialType\": \"basalt
          glass\",\n   \"referenceValueSource\": \"Jochum et al. 2005\"}\n\nA row
          object MUST carry the 'standard' key, the column that identifies the standard
          named in each row. Which values belong here follows the Analysis-Level Tier,
          as for every other keyed table: a Read-Only column is fixed by the procedure
          and its value belongs on the row, an Editable column takes a starting value
          here that an analysis may override.\nThis branch used to be absent, and
          its absence was not a decision -- the description asserted that per-standard
          column values \"live in the analysis record, not here\", which is false
          for a procedure-side standards table whose entire content is per-standard.
          It was also UNSATISFIABLE rather than merely unstated: schema_path_emitter.DEFAULT_ROW_ARRAYS
          lists all five default-row arrays and emits string|DefinedTerm|object for
          each, the overlay narrows this same array, and allOf intersects -- so the
          first sidecar row to path a standards default would have failed with \"{'standard':
          ...} is not valid under any of the given schemas\" while this base read
          as though it allowed exactly that. Measured 2026-11-22: three of the five
          arrays carried the branch (targetSpecies, targetMaterials, monitoredProperties)
          and two did not (this one and ada:defaultReportedProperties)."
        items:
          anyOf:
          - type: string
          - $ref: '#/$defs/DefinedTerm'
          - type: object
            title: Per-standard row
            description: One row of the standards table, keyed by column schema:valueName.
              null records a value that is deliberately absent for this standard rather
              than merely unstated.
            required:
            - standard
            properties:
              standard:
                type: string
                description: The standard named in this row. Becomes a schema:variableMeasured
                  entry on the data product, as every keyed table's identifier column
                  does.
        x-jsonld-id: https://ada.astromat.org/metadata/defaultStandards
    required:
    - ada:standardColumns
    x-jsonld-id: https://ada.astromat.org/metadata/standardTemplate
  ada:calibrationAssignmentTemplate:
    title: Calibration Assignment Template
    description: 'Which standard calibrates which target species, in which target
      material, and in what role. Keyed `target material x target species` -- a CROSS-PRODUCT,
      so a row names both halves.

      THIS IS THE SECOND OF TWO TABLES, and the split is the whole point. ada:standardTemplate
      IDENTIFIES the standards; this one records what each one calibrates. One table
      cannot do both jobs: a standard calibrates several target species (one natural
      kaersutite calibrates Si, Fe and Mg) and the SAME material takes different roles
      for different phases (San Carlos olivine is a primary calibration standard for
      one phase and a secondary for another). So the role belongs to the ASSIGNMENT,
      not to the standard, and every repetition lives here: a kaersutite calibrating
      three species is three rows here and ONE row of the standards table. Settled
      with Ruolin on https://github.com/amds-ldeo/tapp/issues/22 (2026-11-19/20),
      delivered in tapp `2a96259`.

      THERE IS DELIBERATELY NO ROLE COLUMN. The role is the COLUMN IDENTITY -- `calibrationStandard`
      is the primary-calibration role and `qualityControlStandards` the secondary
      (quality-control) role -- rather than a value in a role column. That was the
      one change from the first proposal, and it is what lets each technique restrict
      its own roles through ordinary column narrowing instead of SHACL. A row''s value
      in either column NAMES an entry in ada:defaultStandards; it does not repeat
      the standard''s own facts, which stay in the standards table.

      TWO STANDARD-NAMING FIELDS ARE NOT HERE, and their absence is a decision. `Interference
      Correction Standard` (EPMA, SEM, SEM_Composition) and `delta or epsilon Value
      Reference Standard` (Solution MC) are keyed by BARE `target species`, with no
      target-material context, so they cannot sit in this table -- one table per key,
      and a different key is a different table. They are columns of ada:targetSpeciesTemplate
      instead, which is the right home for the reason their key says: an interference
      overlap and a delta scale do not depend on the phase.

      The cross-product key is why ada:calibrationAssignmentColumns requires TWO key
      columns rather than one. Both are the EXISTING identifier columns of the domains
      they name, not new shapes, so a row of this table joins to the target-material
      and target-species tables on the same column names they already use.'
    type: object
    properties:
      ada:calibrationAssignmentColumns:
        title: Calibration Assignment Columns
        type: array
        description: Columns of the calibration-assignment table. Must include exactly
          one column with schema:valueName "targetMaterial" and exactly one with "targetSpecies"
          -- the two halves of the row key -- alongside the role columns that name
          standards.
        minItems: 1
        items:
          $ref: '#/$defs/CalibrationAssignmentColumn'
        allOf:
        - contains:
            $ref: '#/$defs/TargetMaterialIdentifierColumn'
          maxContains: 1
        - contains:
            $ref: '#/$defs/TargetSpeciesIdentifierColumn'
          maxContains: 1
        x-jsonld-id: https://ada.astromat.org/metadata/calibrationAssignmentColumns
      ada:defaultCalibrationAssignments:
        title: Default Calibration Assignments
        type: array
        description: "The assignments this procedure uses by default -- the ROWS of
          the table. An entry is a bare string or a schema:DefinedTerm, or a ROW OBJECT
          keyed by the schema:valueName of the columns declared in ada:calibrationAssignmentColumns:\n\n
          \ {\"targetMaterial\": \"olivine\", \"targetSpecies\": \"Mg\",\n   \"calibrationStandard\":
          \"USNM San Carlos olivine 111312\",\n   \"qualityControlStandards\": \"Springwater
          olivine\"}\n\nA row object MUST carry both key columns, because a value
          assigned to only one half of the cross-product names no assignment: \"olivine\"
          alone does not say which species, and \"Mg\" alone does not say in which
          phase."
        items:
          anyOf:
          - type: string
          - $ref: '#/$defs/DefinedTerm'
          - type: object
            title: Per-assignment row
            description: One row of the calibration-assignment table, keyed by column
              schema:valueName. null records a value deliberately absent for this
              assignment rather than merely unstated.
            required:
            - targetMaterial
            - targetSpecies
        x-jsonld-id: https://ada.astromat.org/metadata/defaultCalibrationAssignments
    required:
    - ada:calibrationAssignmentColumns
    x-jsonld-id: https://ada.astromat.org/metadata/calibrationAssignmentTemplate
  dqv:hasQualityMeasurement:
    description: Quality measurements that characterize the method's expected performance
      (e.g. analytical precision, accuracy, counting statistics error). Uses the CDIF
      qualityMeasure building block.
    type: array
    items:
      $ref: '#/$defs/QualityMeasure'
    x-jsonld-id: http://www.w3.org/ns/dqv#hasQualityMeasurement
  schema:relatedLink:
    title: Method References
    type: array
    description: Publications, Zenodo records, or other references reports describing
      or evaluating this method.
    items:
      $ref: https://raw.githubusercontent.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks/refs/tags/snapshot-2026-12-16/_sources/schemaorgProperties/labeledLink/schema.yaml
    x-jsonld-id: http://schema.org/relatedLink
  schema:funding:
    title: Funding Source
    type: array
    items:
      $ref: https://raw.githubusercontent.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks/refs/tags/snapshot-2026-12-16/_sources/schemaorgProperties/monetaryGrant/schema.yaml
    x-jsonld-id: http://schema.org/funding
  schema:license:
    title: Method License
    description: Legal statement of conditions for use and access of this method description
    type: array
    minItems: 0
    items:
      anyOf:
      - type: string
      - $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/creativeWork/schema.yaml
    x-jsonld-id: http://schema.org/license
  schema:variableMeasured:
    title: Reported Variables
    description: "Variables / properties this procedure reports (e.g. detection limit,
      limit of quantification, calibration factor, uncertainty propagation method),
      each modeled as a schema:PropertyValueSpecification (a procedure-level default,
      carrying schema:defaultValue) or a schema:PropertyValue (a measured value, carrying
      schema:value), keyed by schema:name. A technique profile enumerates the reported
      properties it defines; a dataset instance overrides each schema:defaultValue
      with a schema:value. Left open here \u2014 the technique overlay narrows it."
    type: array
    items:
      type: object
      properties:
        '@type':
          type: array
          items:
            type: string
        schema:name:
          type: string
          x-jsonld-id: http://schema.org/name
        ada:dataType:
          type: string
          x-jsonld-id: https://ada.astromat.org/metadata/dataType
        schema:defaultValue:
          x-jsonld-id: http://schema.org/defaultValue
        schema:value:
          x-jsonld-id: http://schema.org/value
    x-jsonld-id: http://schema.org/variableMeasured
required:
- '@context'
- '@type'
- schema:name
- schema:measurementTechnique
$defs:
  RoleTool:
    type: string
    enum:
    - acquisition
    - dataReduction
    - processing
    - visualization
    description: 'Role this software plays in the analytical workflow. THE ONE HOME
      for this enum: geochemBaseProfile $refs it rather than restating it, and the
      ada_metadata_forms app READS it from the resolved output. Do not inline a copy
      anywhere.'
  RoleReagent:
    type: string
    enum:
    - primaryStandard
    - secondaryStandard
    - blankMaterial
    - coatingMaterial
    - reagent
    description: Role of this material in the method. THE ONE HOME for this enum,
      as RoleTool above. interferenceStandard and referenceMaterial were retired 2026-12-18
      against 0 uses in ada2, ada_subjects and method_registry.
  WorkflowHowTo:
    type: object
    description: The method's standard workflow expressed as a schema:HowTo. Contains
      an ordered array of workflow steps in schema:step, where each step is a schema:Action
      + schema:HowToStep.
    properties:
      '@type':
        type: array
        items:
          type: string
        contains:
          const: schema:HowTo
        minItems: 1
      '@id':
        type: string
      schema:name:
        type: string
        description: Name of the workflow (e.g. "EPMA WDS analytical workflow").
        x-jsonld-id: http://schema.org/name
      schema:description:
        type: string
        description: Overview of the workflow.
        x-jsonld-id: http://schema.org/description
      schema:url:
        type: string
        format: uri
        description: URL to a published protocol document.
        x-jsonld-id: http://schema.org/url
      schema:step:
        type: array
        description: Ordered sequence of workflow steps. Each step is a schema:Action
          + schema:HowToStep describing a distinct phase of the analytical procedure.
          This shape carries NO sample-preparation requirement, because it is used
          for a STEP's sub-workflow as well as for a method's top-level workflow;
          see MethodWorkflowHowTo for the method form that does require one.
        items:
          $ref: '#/$defs/WorkflowStep'
        x-jsonld-id: http://schema.org/step
    required:
    - '@type'
    - schema:step
  MethodWorkflowHowTo:
    description: 'A method''s standard workflow: a WorkflowHowTo that must also include
      exactly one sample-preparation step (schema:name "Sample preparation" with schema:additionalType
      containing "bios:LabProcess"); its schema:position is left to the protocol author.

      Separate from WorkflowHowTo because that shape is ALSO the sub-workflow of a
      single step (WorkflowStep.schema:actionProcess), and requiring sample preparation
      there is wrong -- a step''s sub-workflow is the breakdown of that one step,
      so a sample-preparation step broken into mount / grind / polish / coat would
      have needed a nested "Sample preparation" inside itself. Both references pointed
      at one $def, so the method''s requirement reached every sub-workflow. Nothing
      exercised it, as no example nests a sub-workflow.'
    allOf:
    - $ref: '#/$defs/WorkflowHowTo'
    - type: object
      properties:
        schema:step:
          type: array
          contains:
            type: object
            description: a sample preparation step is required.
            properties:
              schema:name:
                const: Sample preparation
                x-jsonld-id: http://schema.org/name
              schema:additionalType:
                type: array
                contains:
                  anyOf:
                  - const: bios:LabProcess
                  - type: object
                    required:
                    - '@id'
                    properties:
                      '@id':
                        const: bios:LabProcess
                x-jsonld-id: http://schema.org/additionalType
            required:
            - schema:name
            - schema:additionalType
          maxContains: 1
          x-jsonld-id: http://schema.org/step
      required:
      - schema:step
  WorkflowStep:
    type: object
    description: A single step in the analytical workflow, modeled as a schema:Action
      + schema:HowToStep. Each step describes a distinct phase such as sample preparation,
      instrument calibration, data acquisition, data processing, or quality control.
      Steps carry their own parameters, instruments, reagents, and may contain sub-steps
      via schema:actionProcess.
    properties:
      '@type':
        description: 'Both are required. schema:Action carries the schema.org process
          semantics this model is built on; schema:HowToStep is what schema.org itself
          expects of a value of schema:step on a schema:HowTo, and omitting it made
          these steps invalid against the plain schema.org reading -- and against
          the base cdifProvActivity, whose own step shape requires schema:HowToStep.
          The two shapes disagreed, which is observable in the examples: 565 steps
          carried cdi:Activity + schema:Action and 15 carried schema:HowToStep, depending
          on which side emitted them.

          cdi:Activity was required too until 2026-11-11, and was dropped with the
          TAPP''s own: no step carries any DDI-CDI process property, and in DDI-CDI
          the class names a run, not a plan. A plan step and a run step are typed
          alike. It is still accepted, as any further type is.'
        type: array
        items:
          type: string
        minItems: 2
        allOf:
        - contains:
            const: schema:Action
        - contains:
            const: schema:HowToStep
      '@id':
        type: string
      schema:name:
        type: string
        description: Name of this workflow step (e.g. "Sample preparation").
        x-jsonld-id: http://schema.org/name
      schema:description:
        type: string
        description: Detailed description of what this step involves.
        x-jsonld-id: http://schema.org/description
      schema:position:
        type: integer
        description: Ordinal position in the workflow sequence (1-based).
        x-jsonld-id: http://schema.org/position
      schema:additionalType:
        description: Further classification of this step (e.g. bios:LabProcess for
          wet-lab steps, schema:CreateAction for production steps). A CURIE may also
          be written as a JSON-LD IRI reference, which is what CDIF's schemaorgProperties/additionalProperty
          SHACL asks for; the `contains` on the method's schema:step accepts either
          serialization, so widening here cannot orphan the sample-preparation requirement.
        type: array
        items:
          $ref: https://raw.githubusercontent.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks/refs/tags/snapshot-2026-12-16/_sources/cdifDataType/cdifConceptOrTermOrString/schema.yaml
        x-jsonld-id: http://schema.org/additionalType
      schema:instrument:
        description: 'The instruments, computational tools and reagents used in this
          step, as on the plan: each item one of the three kinds (see PlanResource),
          or a sealed {@id} reference to one described elsewhere -- typically an instrument
          the plan already describes. Always an array; a single instrument object
          was accepted here until 2026-11-11.'
        type: array
        items:
          anyOf:
          - type: object
            additionalProperties: false
            properties:
              '@id':
                type: string
            required:
            - '@id'
          - $ref: '#/$defs/PlanResource'
        x-jsonld-id: http://schema.org/instrument
      bios:computationalTool:
        description: 'Superseded: a computational tool is a schema:instrument item
          of the software kind (Wikidata Q7397). Move it there.'
        not: {}
        x-jsonld-id: https://bioschemas.org/computationalTool
      bios:reagent:
        description: 'Superseded: a reagent is a schema:instrument item of the reagent
          kind (Wikidata Q2356542). Move it there.'
        not: {}
        x-jsonld-id: https://bioschemas.org/reagent
      prov:used:
        description: 'Superseded: a step''s inputs are schema:object. Move them there.'
        not: {}
        x-jsonld-id: http://www.w3.org/ns/prov#used
      schema:result:
        description: Output entity produced by this step (can be referenced as input
          by a subsequent step).
        anyOf:
        - type: string
        - type: object
          required:
          - '@id'
          additionalProperties: false
          properties:
            '@id':
              type: string
        x-jsonld-id: http://schema.org/result
      schema:object:
        description: 'The input(s) of this step: a reference to a prior step whose
          result is the input (action chaining), or the entities it consumed or referenced
          (e.g. a prepared sample). One value or an array of them, each a string or
          a sealed {@id} reference -- the shape the step''s prov:used inputs had before
          they moved here on 2026-11-11.'
        anyOf:
        - type: string
        - type: object
          required:
          - '@id'
          additionalProperties: false
          properties:
            '@id':
              type: string
        - type: array
          items:
            anyOf:
            - type: string
            - type: object
              required:
              - '@id'
              additionalProperties: false
              properties:
                '@id':
                  type: string
        x-jsonld-id: http://schema.org/object
      schema:additionalProperty:
        description: Step-specific parameters (e.g. beam conditions for the acquisition
          step, matrix correction settings for the data processing step). Editable
          parameters are schema:PropertyValueSpecification entries (a default the
          analyst may override); read-only parameters are schema:PropertyValue entries
          carrying the fixed protocol value.
        type: array
        items:
          anyOf:
          - $ref: '#/$defs/MethodParameter'
          - $ref: '#/$defs/MethodParameterValue'
        x-jsonld-id: http://schema.org/additionalProperty
      schema:actionProcess:
        description: Sub-workflow for this step, expressed as a nested schema:HowTo
          with its own ordered steps. Use for steps that have a multi-phase internal
          procedure (e.g. sample preparation with mount, grind, polish, coat).
        $ref: '#/$defs/WorkflowHowTo'
        x-jsonld-id: http://schema.org/actionProcess
      dqv:hasQualityMeasurement:
        description: Quality measurements specific to this workflow step.
        type: array
        items:
          $ref: '#/$defs/QualityMeasure'
        x-jsonld-id: http://www.w3.org/ns/dqv#hasQualityMeasurement
    required:
    - '@type'
    - schema:name
    - schema:position
  MethodParameter:
    type: object
    description: 'A parameter specification for the method, typed as schema:PropertyValueSpecification.
      Uses schema.org properties for value constraints (defaultValue, minValue, maxValue,
      readonlyValue, valueRequired) and ada: extensions for analytical method semantics
      (fieldScope, category, tier). Link to a controlled vocabulary via schema:inDefinedTermSet.'
    properties:
      '@type':
        type: array
        items:
          type: string
        contains:
          const: schema:PropertyValueSpecification
        minItems: 1
      schema:name:
        type: string
        description: Human-readable display label (e.g. "Accelerating Voltage").
        x-jsonld-id: http://schema.org/name
      schema:valueName:
        type: string
        description: Machine-readable parameter name for serialization (e.g. "acceleratingVoltage").
        x-jsonld-id: http://schema.org/valueName
      schema:description:
        type: string
        description: Guidance text shown to the user in the form.
        x-jsonld-id: http://schema.org/description
      schema:propertyID:
        description: URI identifying this parameter type in a formal vocabulary. Links
          to a skos:Concept or similar term definition. URI-shape values MUST be serialized
          as JSON-LD IRI references ({"@id":"..."}).
        type: array
        minItems: 1
        items:
          $ref: '#/$defs/PropertyIDValue'
        x-jsonld-id: http://schema.org/propertyID
      schema:inDefinedTermSet:
        description: "Controlled vocabulary providing allowed values for this parameter.
          When present, form renders a dropdown/select populated from the vocabulary.
          Four shapes are accepted: (1) a plain URI string identifying an external
          SKOS ConceptScheme; (2) an object reference ({\"@id\": \"<uri>\"}) to a
          vocabulary defined elsewhere; (3) a LabeledLink (LinkRole with name and
          URL); (4) an inline schema:DefinedTermSet enumerating the allowed values\n
          \   as schema:DefinedTerm objects (replaces the prior ada:enumeration)."
        anyOf:
        - type: string
          format: uri
        - type: object
          additionalProperties: false
          description: Object reference to a vocabulary defined elsewhere.
          properties:
            '@id':
              type: string
              format: uri
          required:
          - '@id'
        - $ref: https://raw.githubusercontent.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks/refs/tags/snapshot-2026-12-16/_sources/schemaorgProperties/labeledLink/schema.yaml
        - type: object
          additionalProperties: false
          description: Inline schema:DefinedTermSet listing the allowed values as
            schema:DefinedTerm objects. Use when no external vocabulary URI is available;
            replaces the deprecated ada:enumeration property.
          properties:
            '@type':
              const: schema:DefinedTermSet
            schema:name:
              type: string
              description: Human-readable name of this vocabulary, for a form generator
                or the ADA metadata viewer. REQUIRED IN EFFECT BY CDIF, whose cdifd:CDIFDefinedTermShape
                holds that a term set must carry a name or an identifier; an inline
                set has no @id to offer, so the name is the only way it can conform.
                This branch was additionalProperties:false over @type and schema:hasDefinedTerm
                alone until 2026-11-23, which made the sole labelling CDIF accepts
                invalid -- a contradiction neither side could see, because CDIF's
                shapes had never been vendored and so had never run against these
                examples.
              x-jsonld-id: http://schema.org/name
            schema:hasDefinedTerm:
              type: array
              minItems: 1
              items:
                type: object
                properties:
                  '@type':
                    const: schema:DefinedTerm
                  schema:termCode:
                    type: string
                    x-jsonld-id: http://schema.org/termCode
                  schema:name:
                    type: string
                    description: Human-readable label for this term. Accepted here
                      before 2026-11-23 only because these items carry no additionalProperties:false;
                      declared explicitly now, since a property the viewer and CDIF's
                      shape both read should not be reachable by omission. Generated
                      examples set it from schema:termCode, which for these enumerations
                      IS the label.
                    x-jsonld-id: http://schema.org/name
                required:
                - '@type'
                - schema:termCode
              x-jsonld-id: http://schema.org/hasDefinedTerm
          required:
          - '@type'
          - schema:hasDefinedTerm
        x-jsonld-id: http://schema.org/inDefinedTermSet
      schema:defaultValue:
        description: The default value for this parameter. For constant parameters
          (readonlyValue=true), this is the fixed value. For editable parameters,
          this is the pre-filled default.
        anyOf:
        - type: string
        - type: number
        - type: boolean
        x-jsonld-id: http://schema.org/defaultValue
      schema:readonlyValue:
        type: boolean
        description: true = constant, fixed for every session (read-only in form).
          false = editable (default or optional depending on valueRequired).
        x-jsonld-id: http://schema.org/readonlyValue
      schema:valueRequired:
        type: boolean
        description: 'true = must be provided (mandatory). false = optional. Combined
          with readonlyValue: readonly+required = constant mandatory; !readonly+required
          = editable mandatory; !readonly+!required = optional.'
        x-jsonld-id: http://schema.org/valueRequired
      schema:minValue:
        type: number
        description: Minimum allowed numeric value. Defines the lower bound of a valid
          range at the method level; specific values within this range may be set
          per element in ada:targetSpeciesTemplate.
        x-jsonld-id: http://schema.org/minValue
      schema:maxValue:
        type: number
        description: Maximum allowed numeric value. Upper bound of valid range.
        x-jsonld-id: http://schema.org/maxValue
      schema:stepValue:
        type: number
        description: Granularity expected of the value (e.g. 0.1 for nA).
        x-jsonld-id: http://schema.org/stepValue
      schema:valuePattern:
        type: string
        description: Regex pattern for validating string values.
        x-jsonld-id: http://schema.org/valuePattern
      schema:multipleValues:
        type: boolean
        description: Whether multiple values are allowed (default false).
        x-jsonld-id: http://schema.org/multipleValues
      ada:fieldScope:
        type: string
        enum:
        - method
        - session
        - element
        description: Whether this parameter is fixed at the method level, varies per
          analytical session, or is element-specific.
        x-jsonld-id: https://ada.astromat.org/metadata/fieldScope
      ada:category:
        description: Grouping label for form layout (e.g. "Beam Conditions", "Data
          Processing", "Quality Control"). String for simple cases; DefinedTerm to
          link to a controlled vocabulary of parameter categories.
        anyOf:
        - type: string
        - $ref: '#/$defs/DefinedTerm'
        x-jsonld-id: https://ada.astromat.org/metadata/category
      ada:dataType:
        type: string
        enum:
        - string
        - number
        - integer
        - boolean
        - date
        - uri
        description: 'Expected data type for the parameter value. For a keyed-table
          column this names the ITEM type: a column whose cells hold several values
          declares `string` here and its rows carry an array of strings. Multiplicity
          is carried by the row value''s shape, not by this enum, because no TAPP
          workbook field declares it.'
        x-jsonld-id: https://ada.astromat.org/metadata/dataType
      schema:unitText:
        type: string
        description: Unit of measure label (e.g. "kV", "nA", "um").
        x-jsonld-id: http://schema.org/unitText
      schema:unitCode:
        description: URI for unit of measure (QUDT preferred).
        anyOf:
        - type: string
        - $ref: '#/$defs/DefinedTerm'
        x-jsonld-id: http://schema.org/unitCode
      ada:cdifPropertyPath:
        type: string
        description: The CDIF building block property path this parameter maps to.
          Used for JSON-LD serialisation.
        x-jsonld-id: https://ada.astromat.org/metadata/cdifPropertyPath
      ada:tier:
        type: string
        enum:
        - M
        - R
        - O
        description: Mandatory / Recommended / Optional tier from the metadata profile.
          Informs validation strictness.
        x-jsonld-id: https://ada.astromat.org/metadata/tier
    required:
    - schema:name
    - ada:fieldScope
    - ada:dataType
  MethodParameterValue:
    type: object
    description: A read-only method parameter carrying the fixed protocol value, typed
      as schema:PropertyValue. Used for Advanced-protocol parameters that the analyst
      cannot change (the value is set by the protocol). The value is in schema:value;
      the human-readable label is in schema:name. Contrast with MethodParameter (schema:PropertyValueSpecification),
      used for editable parameters.
    properties:
      '@type':
        type: array
        items:
          type: string
        contains:
          const: schema:PropertyValue
        minItems: 1
      schema:name:
        type: string
        description: Human-readable display label (e.g. "Ablation Cell Type").
        x-jsonld-id: http://schema.org/name
      schema:propertyID:
        description: URI identifying this parameter type in a formal vocabulary. URI-shape
          values MUST be serialized as JSON-LD IRI references ({"@id":"..."}).
        type: array
        minItems: 1
        items:
          $ref: '#/$defs/PropertyIDValue'
        x-jsonld-id: http://schema.org/propertyID
      schema:value:
        description: The fixed protocol value for this read-only parameter.
        x-jsonld-id: http://schema.org/value
      schema:unitText:
        type: string
        description: Unit of measure label (e.g. "kV", "nA", "um").
        x-jsonld-id: http://schema.org/unitText
    required:
    - schema:name
    - schema:value
  KeyedTableColumn:
    type: object
    description: Definition of one column of a KEYED TABLE, typed as schema:PropertyValueSpecification.
      A keyed table has one row per member of some domain -- a target species, a reported
      property, a monitored property -- and one column per field whose value repeats
      over that domain (the TAPP workbook's `Keyed By` column). Rows become schema:variableMeasured
      entries; columns become schema:additionalProperty within each. TargetSpeciesColumn
      and ReportedPropertyColumn are the two domains modelled so far; both are this
      shape.
    properties:
      '@type':
        type: array
        items:
          type: string
        contains:
          const: schema:PropertyValueSpecification
        minItems: 1
      schema:name:
        type: string
        description: Human-readable column label (e.g. "Diffracting Crystal").
        x-jsonld-id: http://schema.org/name
      schema:valueName:
        type: string
        description: Machine-readable column identifier (e.g. "diffractingCrystal").
        x-jsonld-id: http://schema.org/valueName
      schema:description:
        type: string
        description: Guidance text for this column.
        x-jsonld-id: http://schema.org/description
      schema:propertyID:
        description: URI identifying this column's parameter type in a formal vocabulary.
          URI-shape values MUST be serialized as JSON-LD IRI references ({"@id":"..."}).
        type: array
        minItems: 1
        items:
          $ref: '#/$defs/PropertyIDValue'
        x-jsonld-id: http://schema.org/propertyID
      schema:inDefinedTermSet:
        description: "Controlled vocabulary providing allowed values for this column.
          Four shapes are accepted: (1) a plain URI string identifying an external
          SKOS ConceptScheme; (2) an object reference ({\"@id\": \"<uri>\"}) to a
          vocabulary defined elsewhere; (3) a LabeledLink (LinkRole with name and
          URL); (4) an inline schema:DefinedTermSet enumerating the allowed values\n
          \   as schema:DefinedTerm objects (replaces the prior ada:enumeration)."
        anyOf:
        - type: string
          format: uri
        - type: object
          additionalProperties: false
          description: Object reference to a vocabulary defined elsewhere.
          properties:
            '@id':
              type: string
              format: uri
          required:
          - '@id'
        - $ref: https://raw.githubusercontent.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks/refs/tags/snapshot-2026-12-16/_sources/schemaorgProperties/labeledLink/schema.yaml
        - type: object
          additionalProperties: false
          description: Inline schema:DefinedTermSet listing the allowed values as
            schema:DefinedTerm objects. Use when no external vocabulary URI is available;
            replaces the deprecated ada:enumeration property.
          properties:
            '@type':
              const: schema:DefinedTermSet
            schema:name:
              type: string
              description: Human-readable name of this vocabulary, for a form generator
                or the ADA metadata viewer. REQUIRED IN EFFECT BY CDIF, whose cdifd:CDIFDefinedTermShape
                holds that a term set must carry a name or an identifier; an inline
                set has no @id to offer, so the name is the only way it can conform.
                This branch was additionalProperties:false over @type and schema:hasDefinedTerm
                alone until 2026-11-23, which made the sole labelling CDIF accepts
                invalid -- a contradiction neither side could see, because CDIF's
                shapes had never been vendored and so had never run against these
                examples.
              x-jsonld-id: http://schema.org/name
            schema:hasDefinedTerm:
              type: array
              minItems: 1
              items:
                type: object
                properties:
                  '@type':
                    const: schema:DefinedTerm
                  schema:termCode:
                    type: string
                    x-jsonld-id: http://schema.org/termCode
                  schema:name:
                    type: string
                    description: Human-readable label for this term. Accepted here
                      before 2026-11-23 only because these items carry no additionalProperties:false;
                      declared explicitly now, since a property the viewer and CDIF's
                      shape both read should not be reachable by omission. Generated
                      examples set it from schema:termCode, which for these enumerations
                      IS the label.
                    x-jsonld-id: http://schema.org/name
                required:
                - '@type'
                - schema:termCode
              x-jsonld-id: http://schema.org/hasDefinedTerm
          required:
          - '@type'
          - schema:hasDefinedTerm
        x-jsonld-id: http://schema.org/inDefinedTermSet
      schema:defaultValue:
        description: Default value for this column (pre-filled per row).
        anyOf:
        - type: string
        - type: number
        - type: boolean
        x-jsonld-id: http://schema.org/defaultValue
      schema:readonlyValue:
        type: boolean
        description: true = constant across all target species (read-only column).
        x-jsonld-id: http://schema.org/readonlyValue
      schema:valueRequired:
        type: boolean
        description: true = must be provided for every target-species row.
        x-jsonld-id: http://schema.org/valueRequired
      schema:minValue:
        type: number
        x-jsonld-id: http://schema.org/minValue
      schema:maxValue:
        type: number
        x-jsonld-id: http://schema.org/maxValue
      schema:valuePattern:
        type: string
        x-jsonld-id: http://schema.org/valuePattern
      ada:dataType:
        type: string
        enum:
        - string
        - number
        - integer
        - boolean
        - date
        - uri
        x-jsonld-id: https://ada.astromat.org/metadata/dataType
      schema:unitText:
        type: string
        x-jsonld-id: http://schema.org/unitText
      ada:tier:
        type: string
        enum:
        - M
        - R
        - O
        x-jsonld-id: https://ada.astromat.org/metadata/tier
      ada:cdifPropertyPath:
        type: string
        description: How this column maps into the variableMeasured JSON-LD structure.
        x-jsonld-id: https://ada.astromat.org/metadata/cdifPropertyPath
    required:
    - schema:name
    - ada:dataType
  TargetSpeciesColumn:
    description: One column of the per-target-species parameter table. Structurally
      a KeyedTableColumn; kept as its own name because generated schemas and the shared
      targetSpeciesColumns registry $ref it.
    allOf:
    - $ref: '#/$defs/KeyedTableColumn'
  TargetMaterialColumn:
    description: One column of the per-target-material parameter table. Structurally
      a KeyedTableColumn; kept as its own name because generated schemas and the shared
      targetMaterialColumns registry $ref it.
    allOf:
    - $ref: '#/$defs/KeyedTableColumn'
  StandardIdentifierColumn:
    description: 'The mandatory standard-identifier column, naming the standard used
      in each row. Mirrors ReportedPropertyIdentifierColumn, with one difference that
      matters: it is NOT unique per row, because a row is a standard-by-target pair
      and one standard calibrates several targets. Like the other identifier columns
      it maps into schema:variableMeasured/schema:name, because a procedure''s several
      tables share one logical variable registry rather than owning one each.'
    allOf:
    - $ref: '#/$defs/StandardColumn'
    - type: object
      properties:
        schema:valueName:
          const: standard
          x-jsonld-id: http://schema.org/valueName
        ada:dataType:
          const: string
          x-jsonld-id: https://ada.astromat.org/metadata/dataType
        schema:readonlyValue:
          const: true
          x-jsonld-id: http://schema.org/readonlyValue
        schema:valueRequired:
          const: true
          x-jsonld-id: http://schema.org/valueRequired
        ada:tier:
          const: M
          x-jsonld-id: https://ada.astromat.org/metadata/tier
        ada:cdifPropertyPath:
          const: '#/schema:variableMeasured/schema:name'
          x-jsonld-id: https://ada.astromat.org/metadata/cdifPropertyPath
      required:
      - schema:valueName
      - ada:dataType
      - schema:readonlyValue
      - schema:valueRequired
      - ada:tier
      - ada:cdifPropertyPath
  StandardColumn:
    description: 'One column of the standards table. Structurally a KeyedTableColumn,
      like every other keyed domain''s column. The EPMA template worksheet''s columns
      are the worked example: the standard''s type and material, what it standardizes
      (type and target), which target materials it applies to, the citation for its
      accepted values, and the expected analytical precision and accuracy for that
      standard-target pair.'
    allOf:
    - $ref: '#/$defs/KeyedTableColumn'
  CalibrationAssignmentColumn:
    description: One column of the calibration-assignment table. Structurally a KeyedTableColumn,
      like every other keyed domain's column. Its two key columns are reused from
      the domains they name (TargetMaterialIdentifierColumn and TargetSpeciesIdentifierColumn)
      rather than redeclared, so a row joins to the target-material and target-species
      tables on the column names those tables already use; the remaining columns are
      the roles, one per role, each naming a standard.
    allOf:
    - $ref: '#/$defs/KeyedTableColumn'
  ReportedPropertyColumn:
    description: One column of the reported-property table. The reported properties
      are what the procedure REPORTS -- '206Pb/238U date (Ma)', 'd56Fe (permil vs
      IRMM-014)' -- as distinct from the target species and monitored properties it
      ACQUIRES. Structurally a KeyedTableColumn.
    allOf:
    - $ref: '#/$defs/KeyedTableColumn'
  MonitoredPropertyColumn:
    description: 'One column of the monitored-property table. A monitored property
      is an instrument SELECTION POSITION -- a mass, a Faraday cup, an energy-loss
      edge, an X-ray line. It is not a flavour of target species: the target species
      is what is measured, the monitored property is the position it is measured on,
      and the two are independent. One target species may occupy several monitored
      properties, and MC-ICP-MS cups routinely monitor interferences that are not
      target species at all. Structurally a KeyedTableColumn.'
    allOf:
    - $ref: '#/$defs/KeyedTableColumn'
  MonitoredPropertyIdentifierColumn:
    description: The mandatory monitored-property-identifier column, naming the selection
      position in each row. Mirrors TargetSpeciesIdentifierColumn and ReportedPropertyIdentifierColumn;
      like both it maps into schema:variableMeasured/schema:name, because the variable
      list is shared across a procedure's table parts rather than owned by any one
      of them.
    allOf:
    - $ref: '#/$defs/KeyedTableColumn'
    - type: object
      properties:
        schema:valueName:
          const: monitoredProperty
          x-jsonld-id: http://schema.org/valueName
        ada:dataType:
          const: string
          x-jsonld-id: https://ada.astromat.org/metadata/dataType
        schema:readonlyValue:
          const: true
          x-jsonld-id: http://schema.org/readonlyValue
        schema:valueRequired:
          const: true
          x-jsonld-id: http://schema.org/valueRequired
        ada:tier:
          const: M
          x-jsonld-id: https://ada.astromat.org/metadata/tier
        ada:cdifPropertyPath:
          const: '#/schema:variableMeasured/schema:name'
          x-jsonld-id: https://ada.astromat.org/metadata/cdifPropertyPath
      required:
      - schema:valueName
      - ada:dataType
      - schema:readonlyValue
      - schema:valueRequired
      - ada:tier
      - ada:cdifPropertyPath
  ReportedPropertyIdentifierColumn:
    description: 'The mandatory reported-property identifier column, naming the reported
      variable in each row. Mirrors TargetSpeciesIdentifierColumn: pinned constants
      fix the column''s role as a row identifier rather than an editable parameter.
      Both identifier columns map into schema:variableMeasured/schema:name because
      the variable list is SHARED -- a procedure yields several tables (target species,
      monitored property, reported property) over one logical variable registry, not
      one table per document.'
    allOf:
    - $ref: '#/$defs/KeyedTableColumn'
    - type: object
      properties:
        schema:valueName:
          const: reportedProperty
          x-jsonld-id: http://schema.org/valueName
        ada:dataType:
          const: string
          x-jsonld-id: https://ada.astromat.org/metadata/dataType
        schema:readonlyValue:
          const: true
          x-jsonld-id: http://schema.org/readonlyValue
        schema:valueRequired:
          const: true
          x-jsonld-id: http://schema.org/valueRequired
        ada:tier:
          const: M
          x-jsonld-id: https://ada.astromat.org/metadata/tier
        ada:cdifPropertyPath:
          const: '#/schema:variableMeasured/schema:name'
          x-jsonld-id: https://ada.astromat.org/metadata/cdifPropertyPath
      required:
      - schema:valueName
      - ada:dataType
      - schema:readonlyValue
      - schema:valueRequired
      - ada:tier
      - ada:cdifPropertyPath
  TargetMaterialIdentifierColumn:
    description: The mandatory target-material-identifier column, naming the material
      type in each row. Mirrors TargetSpeciesIdentifierColumn and MonitoredPropertyIdentifierColumn;
      like both it maps into schema:variableMeasured/schema:name, because the material
      a sampling unit hit is recorded as a column of the data table -- the variable
      list is shared across a procedure's table parts rather than owned by any one
      of them.
    allOf:
    - $ref: '#/$defs/TargetMaterialColumn'
    - type: object
      properties:
        schema:valueName:
          const: targetMaterial
          x-jsonld-id: http://schema.org/valueName
        ada:dataType:
          const: string
          x-jsonld-id: https://ada.astromat.org/metadata/dataType
        schema:readonlyValue:
          const: true
          x-jsonld-id: http://schema.org/readonlyValue
        schema:valueRequired:
          const: true
          x-jsonld-id: http://schema.org/valueRequired
        ada:tier:
          const: M
          x-jsonld-id: https://ada.astromat.org/metadata/tier
        ada:cdifPropertyPath:
          const: '#/schema:variableMeasured/schema:name'
          x-jsonld-id: https://ada.astromat.org/metadata/cdifPropertyPath
      required:
      - schema:valueName
      - ada:dataType
      - schema:readonlyValue
      - schema:valueRequired
      - ada:tier
      - ada:cdifPropertyPath
  TargetSpeciesIdentifierColumn:
    description: 'The mandatory target-species-identifier column. Each row in the
      species table must carry a value for this column naming the analyzed constituent
      (e.g. "SiO2", "Fe"). Pinned constants enforce the column''s role: readonly (the
      identifier of a row, not an editable parameter), required, mandatory tier, and
      a fixed mapping into schema:variableMeasured/schema:name. Long-term the value
      space should be a DefinedTermSet; for now a string.'
    allOf:
    - $ref: '#/$defs/TargetSpeciesColumn'
    - type: object
      properties:
        schema:valueName:
          const: targetSpecies
          x-jsonld-id: http://schema.org/valueName
        ada:dataType:
          const: string
          x-jsonld-id: https://ada.astromat.org/metadata/dataType
        schema:readonlyValue:
          const: true
          x-jsonld-id: http://schema.org/readonlyValue
        schema:valueRequired:
          const: true
          x-jsonld-id: http://schema.org/valueRequired
        ada:tier:
          const: M
          x-jsonld-id: https://ada.astromat.org/metadata/tier
        ada:cdifPropertyPath:
          const: '#/schema:variableMeasured/schema:name'
          x-jsonld-id: https://ada.astromat.org/metadata/cdifPropertyPath
      required:
      - schema:valueName
      - ada:dataType
      - schema:readonlyValue
      - schema:valueRequired
      - ada:tier
      - ada:cdifPropertyPath
  KindInstrument:
    description: 'The instrument kind test: schema:additionalType names Wikidata Q3099911
      (measuring instrument), as the entity IRI or the wd: CURIE -- the two spellings
      CDIF''s cdifProvActivity accepts. Used as an `if`, never on its own.'
    type: object
    required:
    - schema:additionalType
    properties:
      schema:additionalType:
        type: array
        contains:
          type: object
          required:
          - '@id'
          properties:
            '@id':
              enum:
              - https://www.wikidata.org/entity/Q3099911
              - wd:Q3099911
        x-jsonld-id: http://schema.org/additionalType
  KindSoftware:
    description: 'The software kind test: schema:additionalType names Wikidata Q7397
      (software), as the entity IRI or the wd: CURIE -- the two spellings CDIF''s
      cdifProvActivity accepts. Used as an `if`, never on its own.'
    type: object
    required:
    - schema:additionalType
    properties:
      schema:additionalType:
        type: array
        contains:
          type: object
          required:
          - '@id'
          properties:
            '@id':
              enum:
              - https://www.wikidata.org/entity/Q7397
              - wd:Q7397
        x-jsonld-id: http://schema.org/additionalType
  KindReagent:
    description: 'The reagent kind test: schema:additionalType names Wikidata Q2356542
      (chemical reagent), as the entity IRI or the wd: CURIE -- the two spellings
      CDIF''s cdifProvActivity accepts. Used as an `if`, never on its own.'
    type: object
    required:
    - schema:additionalType
    properties:
      schema:additionalType:
        type: array
        contains:
          type: object
          required:
          - '@id'
          properties:
            '@id':
              enum:
              - https://www.wikidata.org/entity/Q2356542
              - wd:Q2356542
        x-jsonld-id: http://schema.org/additionalType
  PlanResource:
    type: object
    description: 'One item of a plan''s or a step''s schema:instrument: an instrument,
      a computational tool or a reagent / reference material, told apart by the Wikidata
      kind term in schema:additionalType (exactly one of the three), which then pins
      the shape -- the instrument building block, ComputationalTool or Reagent. The
      kind is read from additionalType, not @type, because a reagent can be a schema:Product
      just as an instrument is. Mirrors CDIF''s cdifProvActivity UsedResource, so
      a plan and the analysis event that followed it carry their resources alike.'
    required:
    - schema:additionalType
    oneOf:
    - $ref: '#/$defs/KindInstrument'
    - $ref: '#/$defs/KindSoftware'
    - $ref: '#/$defs/KindReagent'
    allOf:
    - if:
        $ref: '#/$defs/KindInstrument'
      then:
        $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/instrument/schema.yaml
    - if:
        $ref: '#/$defs/KindSoftware'
      then:
        $ref: '#/$defs/ComputationalTool'
    - if:
        $ref: '#/$defs/KindReagent'
      then:
        $ref: '#/$defs/Reagent'
  ComputationalTool:
    type: object
    description: 'Software application used for data acquisition, reduction, or processing:
      a schema:instrument item of the software kind (schema:additionalType contains
      Wikidata Q7397). Follows Bioschemas ComputationalTool pattern. @type is required,
      as CDIF''s Software kind requires it.'
    properties:
      '@type':
        type: array
        items:
          type: string
        contains:
          const: schema:SoftwareApplication
      '@id':
        type: string
      schema:name:
        type: string
        description: Name of the software (e.g. "Probe for EPMA").
        x-jsonld-id: http://schema.org/name
      schema:version:
        type: string
        description: Software version string (e.g. "12.9.5").
        x-jsonld-id: http://schema.org/version
      schema:description:
        type: string
        description: Role or purpose of this tool in the method.
        x-jsonld-id: http://schema.org/description
      schema:url:
        type: string
        format: uri
        description: URL to the software product or documentation.
        x-jsonld-id: http://schema.org/url
      schema:additionalType:
        description: 'Carries the software kind term, {"@id": "https://www.wikidata.org/entity/Q7397"}.'
        type: array
        items:
          $ref: https://raw.githubusercontent.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks/refs/tags/snapshot-2026-12-16/_sources/cdifDataType/cdifConceptOrTermOrString/schema.yaml
        x-jsonld-id: http://schema.org/additionalType
      ada:toolRole:
        $ref: '#/$defs/RoleTool'
        x-jsonld-id: https://ada.astromat.org/metadata/toolRole
    required:
    - '@type'
    - schema:name
  Reagent:
    type: object
    description: 'A reference material, calibration standard, or chemical reagent:
      a schema:instrument item of the reagent kind (schema:additionalType contains
      Wikidata Q2356542). Follows Bioschemas reagent pattern with extensions for geochemistry
      reference materials.'
    properties:
      '@type':
        type: array
        items:
          type: string
        minItems: 1
        description: 'What the material IS, independent of the role it plays here
          (that is ada:reagentRole). One of the three kinds must be present: schema:DefinedTerm
          for a material identified by a registry entry (GeoReM, NIST SRM, USGS);
          schema:Product for a specific catalogued specimen or purchased lot (Smithsonian
          NMNH number, IGSN, in-house standard); schema:ChemicalSubstance for a bulk
          chemical or coating stock.'
        contains:
          enum:
          - schema:DefinedTerm
          - schema:Product
          - schema:ChemicalSubstance
      '@id':
        type: string
        description: Persistent identifier (e.g. IGSN, GeoReM URL).
      schema:name:
        type: string
        description: Name of the material (e.g. "San Carlos olivine").
        x-jsonld-id: http://schema.org/name
      schema:description:
        type: string
        x-jsonld-id: http://schema.org/description
      schema:identifier:
        description: Formal identifier (IGSN, catalog number, GeoReM ID).
        anyOf:
        - type: string
        - type: object
          additionalProperties: false
          properties:
            '@type':
              type: array
              items:
                type: string
              minItems: 1
            schema:propertyID:
              $ref: https://raw.githubusercontent.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks/refs/tags/snapshot-2026-12-16/_sources/cdifDataType/cdifConceptOrTermOrString/schema.yaml
              x-jsonld-id: http://schema.org/propertyID
            schema:value:
              type: string
              x-jsonld-id: http://schema.org/value
        x-jsonld-id: http://schema.org/identifier
      schema:termCode:
        type: string
        description: Registry code for the material on the schema:DefinedTerm path
          (e.g. "SRM 610", "ATHO-G").
        x-jsonld-id: http://schema.org/termCode
      schema:inDefinedTermSet:
        description: The registry the schema:termCode belongs to (GeoReM, NIST SRM
          catalogue, USGS RM list).
        anyOf:
        - type: string
          format: uri
        - type: object
          additionalProperties: false
          properties:
            '@id':
              type: string
              format: uri
            schema:name:
              type: string
              x-jsonld-id: http://schema.org/name
        x-jsonld-id: http://schema.org/inDefinedTermSet
      schema:additionalType:
        description: 'Carries the reagent kind term, {"@id": "https://www.wikidata.org/entity/Q2356542"}.'
        type: array
        items:
          $ref: https://raw.githubusercontent.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks/refs/tags/snapshot-2026-12-16/_sources/cdifDataType/cdifConceptOrTermOrString/schema.yaml
        x-jsonld-id: http://schema.org/additionalType
      ada:reagentRole:
        $ref: '#/$defs/RoleReagent'
        x-jsonld-id: https://ada.astromat.org/metadata/reagentRole
      schema:citation:
        description: Publication reference for the standard's accepted values.
        anyOf:
        - type: string
        - type: object
          additionalProperties: false
          properties:
            '@type':
              type: array
              items:
                type: string
            schema:name:
              type: string
              x-jsonld-id: http://schema.org/name
            schema:url:
              type: string
              format: uri
              x-jsonld-id: http://schema.org/url
        x-jsonld-id: http://schema.org/citation
    required:
    - '@type'
    - schema:name
  PropertyIDValue:
    description: "One value of schema:propertyID: a vocabulary URI, a JSON-LD IRI
      reference, or a DefinedTerm.\nWhether the property holding these is an ARRAY
      depends on which job schema:PropertyValue is doing, because schema.org overloads
      that one class for several things that ought to be distinct (see the CDIF Core
      Implementation Guide, \"Polymorphism of PropertyValue\"):\n\n  * schema:additionalProperty
      and schema:variableMeasured -- a measured or declared parameter.\n    propertyID
      is 0..* there, so it is ALWAYS an array and a consumer iterates without first\n
      \   testing the value's type.\n  * schema:identifier -- an identifier for the
      identifier scheme (DOI, ARK, IGSN). Upstream\n    types that one as a bare string
      or {\"@id\": ...}, never an array, so do NOT wrap it."
    anyOf:
    - type: string
      format: uri
    - type: object
      additionalProperties: false
      required:
      - '@id'
      properties:
        '@id':
          type: string
    - $ref: '#/$defs/DefinedTerm'
  QualityMeasure:
    description: 'CDIF''s qualityMeasure, extended with what an ANALYTICAL quality
      statistic needs beyond a bare value. A precision or accuracy figure is a dataset-level
      metric, not a per-measurement one (Stephen, 2026-11-01): the RSD is dqv:value,
      and the properties below say what that number means. Without them an RSD is
      unusable -- 0.5% at one sigma over three replicates against one standard is
      a different claim from 0.5% at two sigma over thirty against another.

      ada:assessmentMethod is listed here because the workbooks currently BUNDLE it
      into the item name -- ada:analyticalAccuracyAndAssessmentMethod, and the two
      ...AnalyticalPrecisionAndAssessmentMethod spellings -- which is two facts in
      one field. The value belongs in dqv:value and the method beside it.'
    allOf:
    - $ref: https://raw.githubusercontent.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks/refs/tags/snapshot-2026-12-16/_sources/qualityProperties/qualityMeasure/schema.yaml
    - type: object
      properties:
        ada:confidenceLevel:
          title: Confidence Level
          description: The confidence interval the value is quoted at, e.g. "1 sigma",
            "2 sigma", "95%". A string rather than an enum because the corpus has
            not been surveyed for its spellings; a vocabulary belongs here once it
            has.
          type: string
          x-jsonld-id: https://ada.astromat.org/metadata/confidenceLevel
        ada:measurementScope:
          title: Measurement Scope
          description: Over what span the statistic was assessed. Within-session reproducibility
            and between-session (long-term) reproducibility are different claims about
            the same procedure, which is why the TAPP workbooks name them as separate
            items.
          type: string
          enum:
          - within-session
          - between-session
          x-jsonld-id: https://ada.astromat.org/metadata/measurementScope
        ada:measuredStandard:
          title: Measured Standard
          description: The standard this statistic was measured against, as a reference
            INTO the procedure's standards table (ada:standardTemplate) rather than
            a restatement of the material. An accuracy figure without the standard
            behind it cannot be compared with another lab's.
          type: array
          items:
            anyOf:
            - type: string
            - $ref: '#/$defs/DefinedTerm'
          x-jsonld-id: https://ada.astromat.org/metadata/measuredStandard
        ada:assessmentMethod:
          title: Assessment Method
          description: How the statistic was assessed -- repeat measurement of a secondary
            standard, replicate digestions, counting statistics. Currently bundled
            into the workbook item name; see the note above.
          type: string
          x-jsonld-id: https://ada.astromat.org/metadata/assessmentMethod
        ada:numberOfReplicates:
          title: Number of Replicates
          description: 'How many replicates the statistic is based on. Distinct from
            a procedure-level replicate count: this one qualifies THIS measure, and
            three replicates behind an RSD is a weaker claim than thirty.'
          type: integer
          x-jsonld-id: https://ada.astromat.org/metadata/numberOfReplicates
  DefinedTerm:
    $ref: https://raw.githubusercontent.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks/refs/tags/snapshot-2026-12-16/_sources/schemaorgProperties/definedTerm/schema.yaml
x-jsonld-prefixes:
  schema: http://schema.org/
  ada: https://ada.astromat.org/metadata/
  prov: http://www.w3.org/ns/prov#
  cdi: http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/
  bios: https://bioschemas.org/
  nxs: https://manual.nexusformat.org/classes/
  dqv: http://www.w3.org/ns/dqv#
  skos: http://www.w3.org/2004/02/skos/core#
x-bblocks-metadata:
  itemIdentifier: ogch.BaseSchema.tappDefinition
  register: https://amds-ldeo.github.io/geochemBuildingBlocks/build/register.json
  version: '0.3'
  dateOfLastChange: '2026-12-18'

```

Links to the schema:

* YAML version: [schema.yaml](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/tappDefinition/schema.json)
* JSON version: [schema.json](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/tappDefinition/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "schema": "http://schema.org/",
    "ada": "https://ada.astromat.org/metadata/",
    "prov": "http://www.w3.org/ns/prov#",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "bios": "https://bioschemas.org/",
    "nxs": "https://manual.nexusformat.org/classes/",
    "dqv": "http://www.w3.org/ns/dqv#",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/tappDefinition/context.jsonld)

## Sources

* [ADA Metadata Schema v3](https://github.com/amds-ldeo/metadata)
* [OneGeochemistry EPMA Metadata Profile v1.0](https://github.com/amds-ldeo/geochemBuildingBlocks)
* [Bioschemas LabProtocol Profile](https://bioschemas.org/profiles/LabProtocol)
* [DDI-CDI 1.0 Process Model](https://ddialliance.org/Specification/DDI-CDI/1.0/)
* [W3C Data Quality Vocabulary (DQV)](https://www.w3.org/TR/vocab-dqv/)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/amds-ldeo/geochemBuildingBlocks](https://github.com/amds-ldeo/geochemBuildingBlocks)
* Path: `_sources/BaseSchema/tappDefinition`

