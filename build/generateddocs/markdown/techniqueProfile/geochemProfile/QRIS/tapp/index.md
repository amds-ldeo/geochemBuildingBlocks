
# QRIS Technique-Aligned Procedure Profile (qrisTAPP) (Schema)

`ogch.techniqueProfile.geochemProfile.QRIS.tapp` *v0.1*

Quantitative Reflectance Imaging System extension of the base TAPP definition. QRIS has no per-element analyte axis, so no ada:targetSpeciesTemplate is defined, and no mode-flag columns: its ADA componentTypes are pipeline stages of one acquisition, not modes. DRAFT - generated from draftTAPPs/QRIS_TAPP_draft_v2.csv by tools/build_tapp.py; the source table has not been through Phase 0 review.

[*Status*](http://www.opengis.net/def/status): Under development

## Examples

### qrisTAPP example Golish2024
qrisTAPP instance derived from ADA n=13 | Golish2024 | NASA Johnson Space Center | Quantitative Reflectance Imaging System.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "ada": "https://ada.astromat.org/metadata/",
    "ex": "https://example.org/",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "bios": "https://bioschemas.org/",
    "prov": "http://www.w3.org/ns/prov#"
  },
  "@id": "ex:qrisTAPP-Golish2024",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "qris protocol — Golish2024",
  "schema:description": "qrisTAPP instance derived from ADA n=13 | Golish2024 | NASA Johnson Space Center | Quantitative Reflectance Imaging System (publication column of QRIS_TAPP_draft_v2.csv).",
  "ada:instrumentManufacturer": "Custom-built",
  "ada:instrumentModel": "Quantitative Reflectance Imaging System",
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:termCode": "Quantitative Reflectance Imaging System",
      "schema:name": "Quantitative Reflectance Imaging System"
    }
  ],
  "schema:creator": {
    "schema:name": "Golish, Dathon | Fulford, Ruby",
    "@type": [
      "schema:Person"
    ]
  },
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "NASA Johnson Space Center",
    "schema:identifier": "https://ror.org/04xx4z452"
  },
  "schema:funding": [
    {
      "@type": [
        "schema:MonetaryGrant"
      ],
      "schema:name": "None, besides OSIRIS-REx funding | None, besides OSIRIS-REx grant | (+1 more)"
    }
  ],
  "schema:actionProcess": {
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "QRIS analytical workflow",
    "schema:step": [
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Sample preparation",
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1,
        "schema:description": "no value available: schema:description"
      }
    ]
  },
  "ada:calibrationAssignmentTemplate": {
    "ada:calibrationAssignmentColumns": [
      {
        "schema:valueName": "targetMaterial",
        "ada:dataType": "string",
        "schema:readonlyValue": true,
        "schema:valueRequired": true,
        "ada:tier": "M",
        "ada:cdifPropertyPath": "#/schema:variableMeasured/schema:name",
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "no value available: schema:name"
      },
      {
        "schema:valueName": "targetSpecies",
        "ada:dataType": "string",
        "schema:readonlyValue": true,
        "schema:valueRequired": true,
        "ada:tier": "M",
        "ada:cdifPropertyPath": "#/schema:variableMeasured/schema:name",
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "no value available: schema:name"
      }
    ]
  },
  "ada:focalLength": -9999,
  "ada:illuminationColour": "missing",
  "ada:samplingUnitSelectionCriteriaDefault": "no value available: ada:samplingUnitSelectionCriteriaDefault",
  "ada:samplingUnitType": "no value available: ada:samplingUnitType",
  "ada:targetMaterial": "missing",
  "schema:datePublished": "no value available: schema:datePublished"
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "schema": "http://schema.org/",
      "ada": "https://ada.astromat.org/metadata/",
      "ex": "https://example.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "prov": "http://www.w3.org/ns/prov#"
    },
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/QRIS/tapp/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ada": "https://ada.astromat.org/metadata/",
      "ex": "https://example.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "prov": "http://www.w3.org/ns/prov#"
    }
  ],
  "@id": "ex:qrisTAPP-Golish2024",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "qris protocol \u2014 Golish2024",
  "schema:description": "qrisTAPP instance derived from ADA n=13 | Golish2024 | NASA Johnson Space Center | Quantitative Reflectance Imaging System (publication column of QRIS_TAPP_draft_v2.csv).",
  "ada:instrumentManufacturer": "Custom-built",
  "ada:instrumentModel": "Quantitative Reflectance Imaging System",
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:termCode": "Quantitative Reflectance Imaging System",
      "schema:name": "Quantitative Reflectance Imaging System"
    }
  ],
  "schema:creator": {
    "schema:name": "Golish, Dathon | Fulford, Ruby",
    "@type": [
      "schema:Person"
    ]
  },
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "NASA Johnson Space Center",
    "schema:identifier": "https://ror.org/04xx4z452"
  },
  "schema:funding": [
    {
      "@type": [
        "schema:MonetaryGrant"
      ],
      "schema:name": "None, besides OSIRIS-REx funding | None, besides OSIRIS-REx grant | (+1 more)"
    }
  ],
  "schema:actionProcess": {
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "QRIS analytical workflow",
    "schema:step": [
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Sample preparation",
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1,
        "schema:description": "no value available: schema:description"
      }
    ]
  },
  "ada:calibrationAssignmentTemplate": {
    "ada:calibrationAssignmentColumns": [
      {
        "schema:valueName": "targetMaterial",
        "ada:dataType": "string",
        "schema:readonlyValue": true,
        "schema:valueRequired": true,
        "ada:tier": "M",
        "ada:cdifPropertyPath": "#/schema:variableMeasured/schema:name",
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "no value available: schema:name"
      },
      {
        "schema:valueName": "targetSpecies",
        "ada:dataType": "string",
        "schema:readonlyValue": true,
        "schema:valueRequired": true,
        "ada:tier": "M",
        "ada:cdifPropertyPath": "#/schema:variableMeasured/schema:name",
        "@type": [
          "schema:PropertyValueSpecification"
        ],
        "schema:name": "no value available: schema:name"
      }
    ]
  },
  "ada:focalLength": -9999,
  "ada:illuminationColour": "missing",
  "ada:samplingUnitSelectionCriteriaDefault": "no value available: ada:samplingUnitSelectionCriteriaDefault",
  "ada:samplingUnitType": "no value available: ada:samplingUnitType",
  "ada:targetMaterial": "missing",
  "schema:datePublished": "no value available: schema:datePublished"
}
```

#### ttl
```ttl
@prefix ada: <https://ada.astromat.org/metadata/> .
@prefix bios: <https://bioschemas.org/> .
@prefix ex: <https://example.org/> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix schema1: <http://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:qrisTAPP-Golish2024 a schema1:Action,
        schema1:HowTo,
        prov:Plan,
        ada:TAPPDefinition,
        bios:LabProtocol ;
    schema1:actionProcess [ a schema1:HowTo ;
            schema1:name "QRIS analytical workflow" ;
            schema1:step [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "no value available: schema:description" ;
                    schema1:name "Sample preparation" ;
                    schema1:position 1 ] ] ;
    schema1:creator [ a schema1:Person ;
            schema1:name "Golish, Dathon | Fulford, Ruby" ] ;
    schema1:datePublished "no value available: schema:datePublished" ;
    schema1:description "qrisTAPP instance derived from ADA n=13 | Golish2024 | NASA Johnson Space Center | Quantitative Reflectance Imaging System (publication column of QRIS_TAPP_draft_v2.csv)." ;
    schema1:funding [ a schema1:MonetaryGrant ;
            schema1:name "None, besides OSIRIS-REx funding | None, besides OSIRIS-REx grant | (+1 more)" ] ;
    schema1:location [ a schema1:Place ;
            schema1:identifier "https://ror.org/04xx4z452" ;
            schema1:name "NASA Johnson Space Center" ] ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:name "Quantitative Reflectance Imaging System" ;
            schema1:termCode "Quantitative Reflectance Imaging System" ] ;
    schema1:name "qris protocol — Golish2024" ;
    ada:calibrationAssignmentTemplate [ ada:calibrationAssignmentColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "targetMaterial" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "targetSpecies" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ] ;
    ada:focalLength -9999 ;
    ada:illuminationColour "missing" ;
    ada:instrumentManufacturer "Custom-built" ;
    ada:instrumentModel "Quantitative Reflectance Imaging System" ;
    ada:samplingUnitSelectionCriteriaDefault "no value available: ada:samplingUnitSelectionCriteriaDefault" ;
    ada:samplingUnitType "no value available: ada:samplingUnitType" ;
    ada:targetMaterial "missing" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: QRIS Technique-Aligned Procedure Profile (qrisTAPP)
description: 'Quantitative Reflectance Imaging System extension of the base TAPP definition.
  QRIS has no per-element analyte axis, so no ada:targetSpeciesTemplate is defined,
  and no mode-flag columns: its ADA componentTypes are pipeline stages of one acquisition,
  not modes. DRAFT - generated from draftTAPPs/QRIS_TAPP_draft_v2.csv by tools/build_tapp.py;
  the source table has not been through Phase 0 review.'
allOf:
- $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/tappDefinition/schema.yaml
- $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/modules/core/schema.yaml#/$defs/ProcedureIdentification
- $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/modules/samplingUnitSelection/schema.yaml#/$defs/ProcedureIdentification
- $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/modules/calibrationFactor/schema.yaml#/$defs/ProcedureIdentification
- type: object
  properties:
    ada:targetMaterial:
      description: General description of the material type(s) this procedure is designed
        to analyse.
      anyOf:
      - type: string
        enum:
        - Silicate mineral
        - Silicate glass
        - Oxide
        - Sulfide
        - Carbonate
        - Phosphate
        - Metal or alloy
        - Organic matter
        - Bulk regolith or soil
        - Meteorite (bulk)
        - Ice or hydrate
        - Synthetic analogue
        - N/A
        - None
        - missing
      - type: string
      readOnly: true
    schema:object:
      type: array
      items:
        type: object
        allOf:
        - if:
            properties:
              schema:additionalType:
                contains:
                  anyOf:
                  - const: https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample
                  - type: object
                    required:
                    - '@id'
                    properties:
                      '@id':
                        const: https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample
            required:
            - schema:additionalType
          then:
            properties:
              schema:additionalProperty:
                type: array
                items:
                  $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/modules/samplingUnitSelection/schema.yaml#/$defs/Param_Procedure_preAnalysisImagingAndScreening
                allOf:
                - contains:
                    $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/modules/samplingUnitSelection/schema.yaml#/$defs/Param_Procedure_preAnalysisImagingAndScreening
                  minContains: 0
                  maxContains: 1
    ada:instrumentManufacturer:
      description: Manufacturer of the instrument that performs the measurement, recorded
        as a controlled value. Where a procedure couples a sample-introduction system
        to an analysing instrument, this records the analysing instrument. Instrument
        Model gives the specific designation.
      type: string
      enum:
      - Custom-built
      - NASA Johnson Space Center
      - Unknown
      - N/A
      - None
      - missing
      readOnly: true
    ada:instrumentModel:
      description: Model designation of the instrument that performs the measurement,
        including any generation or configuration suffix. Conventionally written with
        the manufacturer name included; Instrument Manufacturer records the vendor
        separately, as a controlled value, so that procedures remain findable by vendor.
      type: string
      readOnly: true
    ada:focalLength:
      description: Focal length of the imaging lens used by this procedure.
      anyOf:
      - type: number
      - type: string
      readOnly: true
    ada:illuminationColour:
      description: Illumination wavelength band(s) the procedure images under. Record
        every band acquired, in the order acquired.
      anyOf:
      - type: string
        enum:
        - Blue
        - Green
        - Red
        - Near-infrared
        - Broadband white
        - Ultraviolet
        - N/A
        - None
        - missing
      - type: string
      schema:inDefinedTermSet: ada:vocab/illumination-colour
      readOnly: true
    schema:additionalProperty:
      type: array
      items:
        anyOf:
        - title: Illumination Level
          description: Illumination intensity setting used for the exposure.
          type: object
          properties:
            '@id':
              const: ada:parameter/qrisTAPP/illuminationLevelDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: illuminationLevelDefault
            schema:name:
              const: Illumination Level
            ada:dataType:
              const: number
            ada:fieldScope:
              const: session
            schema:readonlyValue:
              const: false
            ada:tier:
              const: R
            schema:defaultValue:
              anyOf:
              - type: number
              - type: string
            schema:unitText:
              const: '%'
          required:
          - '@id'
          - '@type'
          - schema:valueName
          - schema:name
          - ada:dataType
          - ada:fieldScope
        - title: Exposure Time
          description: Detector exposure time per frame.
          type: object
          properties:
            '@id':
              const: ada:parameter/qrisTAPP/exposureTimeDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: exposureTimeDefault
            schema:name:
              const: Exposure Time
            ada:dataType:
              const: number
            ada:fieldScope:
              const: session
            schema:readonlyValue:
              const: false
            ada:tier:
              const: R
            schema:defaultValue:
              anyOf:
              - type: number
              - type: string
            schema:unitText:
              const: ms
          required:
          - '@id'
          - '@type'
          - schema:valueName
          - schema:name
          - ada:dataType
          - ada:fieldScope
        - $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/modules/core/schema.yaml#/$defs/Param_Procedure_constantsReferenceValues
        - title: Reflectance Standard
          description: Reflectance standard imaged to convert raw counts to calibrated
            reflectance.
          type: object
          properties:
            '@id':
              const: ada:parameter/qrisTAPP/reflectanceStandardDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: reflectanceStandardDefault
            schema:name:
              const: Reflectance Standard
            ada:dataType:
              const: string
            ada:fieldScope:
              const: session
            schema:readonlyValue:
              const: false
            ada:tier:
              const: R
            schema:defaultValue:
              type: string
          required:
          - '@id'
          - '@type'
          - schema:valueName
          - schema:name
          - ada:dataType
          - ada:fieldScope
      allOf:
      - contains:
          title: Illumination Level
          description: Illumination intensity setting used for the exposure.
          type: object
          properties:
            '@id':
              const: ada:parameter/qrisTAPP/illuminationLevelDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: illuminationLevelDefault
            schema:name:
              const: Illumination Level
            ada:dataType:
              const: number
            ada:fieldScope:
              const: session
            schema:readonlyValue:
              const: false
            ada:tier:
              const: R
            schema:defaultValue:
              anyOf:
              - type: number
              - type: string
            schema:unitText:
              const: '%'
          required:
          - '@id'
          - '@type'
          - schema:valueName
          - schema:name
          - ada:dataType
          - ada:fieldScope
        minContains: 0
        maxContains: 1
      - contains:
          title: Exposure Time
          description: Detector exposure time per frame.
          type: object
          properties:
            '@id':
              const: ada:parameter/qrisTAPP/exposureTimeDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: exposureTimeDefault
            schema:name:
              const: Exposure Time
            ada:dataType:
              const: number
            ada:fieldScope:
              const: session
            schema:readonlyValue:
              const: false
            ada:tier:
              const: R
            schema:defaultValue:
              anyOf:
              - type: number
              - type: string
            schema:unitText:
              const: ms
          required:
          - '@id'
          - '@type'
          - schema:valueName
          - schema:name
          - ada:dataType
          - ada:fieldScope
        minContains: 0
        maxContains: 1
      - contains:
          $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/modules/core/schema.yaml#/$defs/Param_Procedure_constantsReferenceValues
        minContains: 0
        maxContains: 1
      - contains:
          title: Reflectance Standard
          description: Reflectance standard imaged to convert raw counts to calibrated
            reflectance.
          type: object
          properties:
            '@id':
              const: ada:parameter/qrisTAPP/reflectanceStandardDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: reflectanceStandardDefault
            schema:name:
              const: Reflectance Standard
            ada:dataType:
              const: string
            ada:fieldScope:
              const: session
            schema:readonlyValue:
              const: false
            ada:tier:
              const: R
            schema:defaultValue:
              type: string
          required:
          - '@id'
          - '@type'
          - schema:valueName
          - schema:name
          - ada:dataType
          - ada:fieldScope
        minContains: 0
        maxContains: 1
    ada:reportedPropertyTemplate:
      type: object
      properties:
        ada:defaultReportedProperties:
          type: array
          items:
            anyOf:
            - type: string
            - $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/tappDefinition/schema.yaml#/$defs/DefinedTerm
            - type: object
      required:
      - ada:defaultReportedProperties
      title: Reported Property Template
  required:
  - ada:targetMaterial
  - ada:instrumentManufacturer
  - ada:instrumentModel
  - ada:focalLength
  - ada:illuminationColour
x-bblocks-metadata:
  itemIdentifier: ogch.techniqueProfile.geochemProfile.QRIS.tapp
  register: https://amds-ldeo.github.io/geochemBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-18'

```

Links to the schema:

* YAML version: [schema.yaml](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/QRIS/tapp/schema.json)
* JSON version: [schema.json](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/QRIS/tapp/schema.yaml)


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
[context.jsonld](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/QRIS/tapp/context.jsonld)

## Sources

* [QRIS_TAPP_draft_v2.csv (TAPP worksheet)](https://github.com/amds-ldeo/geochemBuildingBlocks/tree/main/docs)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/amds-ldeo/geochemBuildingBlocks](https://github.com/amds-ldeo/geochemBuildingBlocks)
* Path: `_sources/techniqueProfile/geochemProfile/QRIS/tapp`

