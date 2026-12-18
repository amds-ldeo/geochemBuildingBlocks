
# Secondary ion mass spectrometry Technique-Aligned Procedure Profile (simsTAPP) (Schema)

`ogch.techniqueProfile.geochemProfile.SIMS.tapp` *v0.1*

Secondary ion mass spectrometry extension of the base TAPP definition. CORE-ONLY DRAFT: the native technique layer is empty. SIMS has no ADA detail schema and no technique-specific property in any ADA record, so there was nothing to seed one from and none was invented. This registers the procedure skeleton and needs Phase 0 seed papers before it says anything SIMS-specific. Generated from draftTAPPs/SIMS_TAPP_draft_v2.csv by tools/build_tapp.py.

[*Status*](http://www.opengis.net/def/status): Under development

## Examples

### simsTAPP example P0
simsTAPP instance derived from ADA n=5 | Marrocchi, Yves | Centre de Recherches Petrographiques et Geochimiques (Nancy, France) | CAMECA IMS-1270E7.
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
  "@id": "ex:simsTAPP-P0",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "sims protocol — P0",
  "schema:description": "simsTAPP instance derived from ADA n=5 | Marrocchi, Yves | Centre de Recherches Petrographiques et Geochimiques (Nancy, France) | CAMECA IMS-1270E7 (publication column of SIMS_TAPP_draft_v2.csv). Reported detail: ada:instrumentManufacturer = CAMECA.",
  "ada:instrumentManufacturer": "Unknown",
  "ada:instrumentModel": "CAMECA IMS-1270E7",
  "ada:reportedPropertyTemplate": {
    "ada:defaultReportedProperties": [
      "Analysis Name",
      "error",
      "d18O corr",
      "2SE",
      "d17O corr",
      "D17O corr"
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
      "schema:termCode": "Secondary ion mass spectrometry",
      "schema:name": "Secondary ion mass spectrometry"
    }
  ],
  "schema:creator": {
    "schema:name": "Marrocchi, Yves",
    "@type": [
      "schema:Person"
    ]
  },
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "Centre de Recherches Petrographiques et Geochimiques (Nancy, France)"
  },
  "schema:funding": [
    {
      "@type": [
        "schema:MonetaryGrant"
      ],
      "schema:name": "This material is supported by the French Centre national d'%C3%A9tudes spatiales (CNES)."
    }
  ],
  "schema:actionProcess": {
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Secondary ion mass spectrometry analytical workflow",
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
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/SIMS/tapp/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ada": "https://ada.astromat.org/metadata/",
      "ex": "https://example.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "prov": "http://www.w3.org/ns/prov#"
    }
  ],
  "@id": "ex:simsTAPP-P0",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "sims protocol \u2014 P0",
  "schema:description": "simsTAPP instance derived from ADA n=5 | Marrocchi, Yves | Centre de Recherches Petrographiques et Geochimiques (Nancy, France) | CAMECA IMS-1270E7 (publication column of SIMS_TAPP_draft_v2.csv). Reported detail: ada:instrumentManufacturer = CAMECA.",
  "ada:instrumentManufacturer": "Unknown",
  "ada:instrumentModel": "CAMECA IMS-1270E7",
  "ada:reportedPropertyTemplate": {
    "ada:defaultReportedProperties": [
      "Analysis Name",
      "error",
      "d18O corr",
      "2SE",
      "d17O corr",
      "D17O corr"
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
      "schema:termCode": "Secondary ion mass spectrometry",
      "schema:name": "Secondary ion mass spectrometry"
    }
  ],
  "schema:creator": {
    "schema:name": "Marrocchi, Yves",
    "@type": [
      "schema:Person"
    ]
  },
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "Centre de Recherches Petrographiques et Geochimiques (Nancy, France)"
  },
  "schema:funding": [
    {
      "@type": [
        "schema:MonetaryGrant"
      ],
      "schema:name": "This material is supported by the French Centre national d'%C3%A9tudes spatiales (CNES)."
    }
  ],
  "schema:actionProcess": {
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Secondary ion mass spectrometry analytical workflow",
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

ex:simsTAPP-P0 a schema1:Action,
        schema1:HowTo,
        prov:Plan,
        ada:TAPPDefinition,
        bios:LabProtocol ;
    schema1:actionProcess [ a schema1:HowTo ;
            schema1:name "Secondary ion mass spectrometry analytical workflow" ;
            schema1:step [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "no value available: schema:description" ;
                    schema1:name "Sample preparation" ;
                    schema1:position 1 ] ] ;
    schema1:creator [ a schema1:Person ;
            schema1:name "Marrocchi, Yves" ] ;
    schema1:datePublished "no value available: schema:datePublished" ;
    schema1:description "simsTAPP instance derived from ADA n=5 | Marrocchi, Yves | Centre de Recherches Petrographiques et Geochimiques (Nancy, France) | CAMECA IMS-1270E7 (publication column of SIMS_TAPP_draft_v2.csv). Reported detail: ada:instrumentManufacturer = CAMECA." ;
    schema1:funding [ a schema1:MonetaryGrant ;
            schema1:name "This material is supported by the French Centre national d'%C3%A9tudes spatiales (CNES)." ] ;
    schema1:location [ a schema1:Place ;
            schema1:name "Centre de Recherches Petrographiques et Geochimiques (Nancy, France)" ] ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:name "Secondary ion mass spectrometry" ;
            schema1:termCode "Secondary ion mass spectrometry" ] ;
    schema1:name "sims protocol — P0" ;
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
    ada:instrumentModel "CAMECA IMS-1270E7" ;
    ada:reportedPropertyTemplate [ ada:defaultReportedProperties "2SE",
                "Analysis Name",
                "D17O corr",
                "d17O corr",
                "d18O corr",
                "error" ;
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
title: Secondary ion mass spectrometry Technique-Aligned Procedure Profile (simsTAPP)
description: 'Secondary ion mass spectrometry extension of the base TAPP definition.
  CORE-ONLY DRAFT: the native technique layer is empty. SIMS has no ADA detail schema
  and no technique-specific property in any ADA record, so there was nothing to seed
  one from and none was invented. This registers the procedure skeleton and needs
  Phase 0 seed papers before it says anything SIMS-specific. Generated from draftTAPPs/SIMS_TAPP_draft_v2.csv
  by tools/build_tapp.py.'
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
  itemIdentifier: ogch.techniqueProfile.geochemProfile.SIMS.tapp
  register: https://amds-ldeo.github.io/geochemBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-18'

```

Links to the schema:

* YAML version: [schema.yaml](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/SIMS/tapp/schema.json)
* JSON version: [schema.json](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/SIMS/tapp/schema.yaml)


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
[context.jsonld](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/SIMS/tapp/context.jsonld)

## Sources

* [SIMS_TAPP_draft_v2.csv (TAPP worksheet)](https://github.com/amds-ldeo/geochemBuildingBlocks/tree/main/docs)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/amds-ldeo/geochemBuildingBlocks](https://github.com/amds-ldeo/geochemBuildingBlocks)
* Path: `_sources/techniqueProfile/geochemProfile/SIMS/tapp`

