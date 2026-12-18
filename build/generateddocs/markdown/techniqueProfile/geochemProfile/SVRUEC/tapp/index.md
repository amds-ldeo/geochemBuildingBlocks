
# Seismic Velocities and Rock Ultrasonic Elastic Constants Technique-Aligned Procedure Profile (svruecTAPP) (Schema)

`ogch.techniqueProfile.geochemProfile.SVRUEC.tapp` *v0.1*

Seismic Velocities and Rock Ultrasonic Elastic Constants extension of the base TAPP definition. CORE-ONLY DRAFT: the native technique layer is empty. SVRUEC has no ADA detail schema and no technique-specific property in any ADA record, so there was nothing to seed one from and none was invented. This registers the procedure skeleton and needs Phase 0 seed papers before it says anything SVRUEC-specific. Generated from draftTAPPs/SVRUEC_TAPP_draft_v2.csv by tools/build_tapp.py.

[*Status*](http://www.opengis.net/def/status): Under development

## Examples

### svruecTAPP example Model5077
svruecTAPP instance derived from ADA n=1 | Hanton, Lincoln | University of Calgary | Olympus Model 5077 PR with 35 MHz ultrasonic bandwidth.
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
  "@id": "ex:svruecTAPP-Model5077",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "svruec protocol — Model5077",
  "schema:description": "svruecTAPP instance derived from ADA n=1 | Hanton, Lincoln | University of Calgary | Olympus Model 5077 PR with 35 MHz ultrasonic bandwidth (publication column of SVRUEC_TAPP_draft_v2.csv). Reported detail: ada:instrumentManufacturer = Olympus.",
  "ada:instrumentManufacturer": "Unknown",
  "ada:instrumentModel": "Olympus Model 5077 PR with 35 MHz ultrasonic bandwidth",
  "ada:reportedPropertyTemplate": {
    "ada:defaultReportedProperties": [
      "Sample ID",
      "Mass (g)",
      "Dimension (mm)",
      "Applied Force (N)",
      "P Wave First Arrival (micro-s)",
      "P Wave Velocity (m/s)"
    ],
    "ada:reportedPropertyColumns": [
      {
        "schema:valueName": "reportedProperty",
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
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:termCode": "Seismic Velocities and Rock Ultrasonic Elastic Constants",
      "schema:name": "Seismic Velocities and Rock Ultrasonic Elastic Constants"
    }
  ],
  "schema:creator": {
    "schema:name": "Hanton, Lincoln",
    "@type": [
      "schema:Person"
    ]
  },
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "University of Calgary"
  },
  "schema:funding": [
    {
      "@type": [
        "schema:MonetaryGrant"
      ],
      "schema:name": "Grant 22EXPOSICA from Planetary Exploration, Space Exploration, Canadian Space Agency. This material is supported by NASA under contract NNM10AA11C issued through the New Frontiers program."
    }
  ],
  "schema:actionProcess": {
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Seismic Velocities and Rock Ultrasonic Elastic Constants analytical workflow",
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
  "schema:variableMeasured": [
    {
      "schema:name": "Calibration Factor and Determination Method",
      "schema:defaultValue": "no value available: schema:defaultValue"
    }
  ],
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
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/SVRUEC/tapp/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ada": "https://ada.astromat.org/metadata/",
      "ex": "https://example.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "prov": "http://www.w3.org/ns/prov#"
    }
  ],
  "@id": "ex:svruecTAPP-Model5077",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "svruec protocol \u2014 Model5077",
  "schema:description": "svruecTAPP instance derived from ADA n=1 | Hanton, Lincoln | University of Calgary | Olympus Model 5077 PR with 35 MHz ultrasonic bandwidth (publication column of SVRUEC_TAPP_draft_v2.csv). Reported detail: ada:instrumentManufacturer = Olympus.",
  "ada:instrumentManufacturer": "Unknown",
  "ada:instrumentModel": "Olympus Model 5077 PR with 35 MHz ultrasonic bandwidth",
  "ada:reportedPropertyTemplate": {
    "ada:defaultReportedProperties": [
      "Sample ID",
      "Mass (g)",
      "Dimension (mm)",
      "Applied Force (N)",
      "P Wave First Arrival (micro-s)",
      "P Wave Velocity (m/s)"
    ],
    "ada:reportedPropertyColumns": [
      {
        "schema:valueName": "reportedProperty",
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
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:termCode": "Seismic Velocities and Rock Ultrasonic Elastic Constants",
      "schema:name": "Seismic Velocities and Rock Ultrasonic Elastic Constants"
    }
  ],
  "schema:creator": {
    "schema:name": "Hanton, Lincoln",
    "@type": [
      "schema:Person"
    ]
  },
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "University of Calgary"
  },
  "schema:funding": [
    {
      "@type": [
        "schema:MonetaryGrant"
      ],
      "schema:name": "Grant 22EXPOSICA from Planetary Exploration, Space Exploration, Canadian Space Agency. This material is supported by NASA under contract NNM10AA11C issued through the New Frontiers program."
    }
  ],
  "schema:actionProcess": {
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Seismic Velocities and Rock Ultrasonic Elastic Constants analytical workflow",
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
  "schema:variableMeasured": [
    {
      "schema:name": "Calibration Factor and Determination Method",
      "schema:defaultValue": "no value available: schema:defaultValue"
    }
  ],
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

ex:svruecTAPP-Model5077 a schema1:Action,
        schema1:HowTo,
        prov:Plan,
        ada:TAPPDefinition,
        bios:LabProtocol ;
    schema1:actionProcess [ a schema1:HowTo ;
            schema1:name "Seismic Velocities and Rock Ultrasonic Elastic Constants analytical workflow" ;
            schema1:step [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "no value available: schema:description" ;
                    schema1:name "Sample preparation" ;
                    schema1:position 1 ] ] ;
    schema1:creator [ a schema1:Person ;
            schema1:name "Hanton, Lincoln" ] ;
    schema1:datePublished "no value available: schema:datePublished" ;
    schema1:description "svruecTAPP instance derived from ADA n=1 | Hanton, Lincoln | University of Calgary | Olympus Model 5077 PR with 35 MHz ultrasonic bandwidth (publication column of SVRUEC_TAPP_draft_v2.csv). Reported detail: ada:instrumentManufacturer = Olympus." ;
    schema1:funding [ a schema1:MonetaryGrant ;
            schema1:name "Grant 22EXPOSICA from Planetary Exploration, Space Exploration, Canadian Space Agency. This material is supported by NASA under contract NNM10AA11C issued through the New Frontiers program." ] ;
    schema1:location [ a schema1:Place ;
            schema1:name "University of Calgary" ] ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:name "Seismic Velocities and Rock Ultrasonic Elastic Constants" ;
            schema1:termCode "Seismic Velocities and Rock Ultrasonic Elastic Constants" ] ;
    schema1:name "svruec protocol — Model5077" ;
    schema1:variableMeasured [ schema1:defaultValue "no value available: schema:defaultValue" ;
            schema1:name "Calibration Factor and Determination Method" ] ;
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
    ada:instrumentManufacturer "Unknown" ;
    ada:instrumentModel "Olympus Model 5077 PR with 35 MHz ultrasonic bandwidth" ;
    ada:reportedPropertyTemplate [ ada:defaultReportedProperties "Applied Force (N)",
                "Dimension (mm)",
                "Mass (g)",
                "P Wave First Arrival (micro-s)",
                "P Wave Velocity (m/s)",
                "Sample ID" ;
            ada:reportedPropertyColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "reportedProperty" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ] ;
    ada:samplingUnitSelectionCriteriaDefault "no value available: ada:samplingUnitSelectionCriteriaDefault" ;
    ada:samplingUnitType "no value available: ada:samplingUnitType" ;
    ada:targetMaterial "missing" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: Seismic Velocities and Rock Ultrasonic Elastic Constants Technique-Aligned
  Procedure Profile (svruecTAPP)
description: 'Seismic Velocities and Rock Ultrasonic Elastic Constants extension of
  the base TAPP definition. CORE-ONLY DRAFT: the native technique layer is empty.
  SVRUEC has no ADA detail schema and no technique-specific property in any ADA record,
  so there was nothing to seed one from and none was invented. This registers the
  procedure skeleton and needs Phase 0 seed papers before it says anything SVRUEC-specific.
  Generated from draftTAPPs/SVRUEC_TAPP_draft_v2.csv by tools/build_tapp.py.'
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
      - WITec
      - Renishaw
      - HORIBA
      - Bruker
      - Thermo Fisher Scientific
      - Custom-built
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
    schema:additionalProperty:
      type: array
      items:
        $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/modules/core/schema.yaml#/$defs/Param_Procedure_constantsReferenceValues
      allOf:
      - contains:
          $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/modules/core/schema.yaml#/$defs/Param_Procedure_constantsReferenceValues
        minContains: 0
        maxContains: 1
  required:
  - ada:targetMaterial
  - ada:instrumentManufacturer
  - ada:instrumentModel
x-bblocks-metadata:
  itemIdentifier: ogch.techniqueProfile.geochemProfile.SVRUEC.tapp
  register: https://amds-ldeo.github.io/geochemBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-18'

```

Links to the schema:

* YAML version: [schema.yaml](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/SVRUEC/tapp/schema.json)
* JSON version: [schema.json](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/SVRUEC/tapp/schema.yaml)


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
[context.jsonld](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/SVRUEC/tapp/context.jsonld)

## Sources

* [SVRUEC_TAPP_draft_v2.csv (TAPP worksheet)](https://github.com/amds-ldeo/geochemBuildingBlocks/tree/main/docs)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/amds-ldeo/geochemBuildingBlocks](https://github.com/amds-ldeo/geochemBuildingBlocks)
* Path: `_sources/techniqueProfile/geochemProfile/SVRUEC/tapp`

