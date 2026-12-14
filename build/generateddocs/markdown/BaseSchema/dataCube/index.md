
# Data Cube Type (Schema)

`ogch.BaseSchema.dataCube` *v0.1*

CDI DimensionalDataStructure for multidimensional data. Defines properties: @type, componentType, dataComponentResource. Uses building blocks: detailL2MS (geochemProperties), cdifDataCube (cdifProperties).

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# Data Cube Type

Describes multidimensional data structures in ADA metadata. Typed as `ada:dataCube` and `cdi:DimensionalDataStructure`. Supports DimensionComponent, MeasureComponent, and AttributeComponent with value domain specifications and value mappings.

## Examples

### Data Cube Type Example
A multi-dimensional data cube for SEM-EDS elemental map cube data.
#### json
```json
{
  "@type": ["ada:dataCube", "cdi:StructuredDataSet"],
  "ada:componentType": "ada:dataCube",
  "ada:dataComponentResource": "cube_SEMEDS_001.hdf5",
  "cdif:hasPhysicalMapping": [
    {
      "@type": ["cdif:LocatorMapping"],
      "cdif:locator": "/map/intensity",
      "cdif:physicalDataType": "https://www.w3.org/TR/xmlschema-2/#float"
    }
  ]
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "schema": "http://schema.org/",
      "ada": "https://ada.astromat.org/metadata/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
      "cdif": "https://w3id.org/cdif/"
    },
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/dataCube/context.jsonld"
  ],
  "@type": [
    "ada:dataCube",
    "cdi:StructuredDataSet"
  ],
  "ada:componentType": "ada:dataCube",
  "ada:dataComponentResource": "cube_SEMEDS_001.hdf5",
  "cdif:hasPhysicalMapping": [
    {
      "@type": [
        "cdif:LocatorMapping"
      ],
      "cdif:locator": "/map/intensity",
      "cdif:physicalDataType": "https://www.w3.org/TR/xmlschema-2/#float"
    }
  ]
}
```

#### ttl
```ttl
@prefix ada: <https://ada.astromat.org/metadata/> .
@prefix cdi: <http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/> .
@prefix cdif: <https://w3id.org/cdif/> .

[] a cdi:StructuredDataSet,
        ada:dataCube ;
    ada:componentType "ada:dataCube" ;
    ada:dataComponentResource "cube_SEMEDS_001.hdf5" ;
    cdif:hasPhysicalMapping [ a cdif:LocatorMapping ;
            cdif:locator "/map/intensity" ;
            cdif:physicalDataType "https://www.w3.org/TR/xmlschema-2/#float" ] .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: Data Cube Type
description: Multi-dimensional data cube structure using DDI-CDI. Typed as ada:dataCube
  and cdi:StructuredDataSet per CDIF 2026 alignment.
allOf:
- type: object
  properties:
    '@type':
      type: array
      items:
        type: string
      minItems: 2
      allOf:
      - contains:
          const: ada:dataCube
      - contains:
          const: cdi:StructuredDataSet
    ada:componentType:
      type: string
      enum:
      - ada:FTICRMSCube
      - ada:GCMSCube
      - ada:L2MSCube
      - ada:LCMSRawData
      - ada:SEMHRCLCube
      - ada:STEMEDSCube
      - ada:STEMEDSTomo
      - ada:STEMEELSCube
      - ada:VNMIRSpectralMap
      - ada:dataCube
      - ada:analysisLocation
      - ada:annotatedImage
      - ada:areaOfInterest
      - ada:basemap
      - ada:calibrationFile
      - ada:code
      - ada:contextPhotography
      - ada:contextVideo
      - ada:inputFile
      - ada:instrumentMetadata
      - ada:logFile
      - ada:methodDescription
      - ada:other
      - ada:plot
      - ada:processingMethod
      - ada:quickLook
      - ada:report
      - ada:samplePreparation
      - ada:shapefile
      - ada:supplementalBasemap
      - ada:supplementaryImage
      - ada:worldFile
      - http://www.opengis.net/def/nil/OGC/0/missing
      description: ADA componentType for a data cube, as a single string. Allowed
        values are constrained at the technique-profile level.
      x-jsonld-id: https://ada.astromat.org/metadata/componentType
    ada:dataComponentResource:
      type: string
      x-jsonld-id: https://ada.astromat.org/metadata/dataComponentResource
- $ref: https://raw.githubusercontent.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks/refs/tags/snapshot-2026-12-08/_sources/cdifDataType/cdifDataCube/schema.yaml
x-jsonld-prefixes:
  schema: http://schema.org/
  ada: https://ada.astromat.org/metadata/
  cdi: http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/
x-bblocks-metadata:
  itemIdentifier: ogch.BaseSchema.dataCube
  register: https://amds-ldeo.github.io/geochemBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-14'

```

Links to the schema:

* YAML version: [schema.yaml](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/dataCube/schema.json)
* JSON version: [schema.json](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/dataCube/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "schema": "http://schema.org/",
    "ada": "https://ada.astromat.org/metadata/",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/dataCube/context.jsonld)

## Sources

* [ADA Metadata Schema v3](https://github.com/amds-ldeo/metadata)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/amds-ldeo/geochemBuildingBlocks](https://github.com/amds-ldeo/geochemBuildingBlocks)
* Path: `_sources/BaseSchema/dataCube`

