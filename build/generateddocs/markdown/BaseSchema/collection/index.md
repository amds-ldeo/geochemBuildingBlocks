
# Collection Type (Schema)

`ogch.BaseSchema.collection` *v0.1*

Set of related files with identical information models or composite datasets. Defines properties: @type, componentType, memberTypes, nFiles, filelist. Uses building blocks: stringArray (geochemProperties).

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# Collection Type

Describes a collection of related files in ADA metadata. Can represent a set of files with identical information models and serialization (a collection), or a heterogeneous set of files constituting a composite dataset. Typed as `ada:collection` and `schema:Collection`.

## Examples

### Collection Type Example
A collection of SEM-EDS elemental map images with file listing.
#### json
```json
{
  "@type": ["ada:collection", "http://schema.org/Collection"],
  "ada:componentType": "ada:SEMEDSElementalMaps",
  "ada:memberTypes": ["ada:SEMEDSElementalMap"],
  "ada:nFiles": 5,
  "ada:filelist": [
    {
      "ada:fileName": "map_Fe_Ka.tif",
      "ada:componentType": "ada:SEMEDSElementalMap",
      "schema:encodingFormat": ["image/tiff"]
    },
    {
      "ada:fileName": "map_Si_Ka.tif",
      "ada:componentType": "ada:SEMEDSElementalMap",
      "schema:encodingFormat": ["image/tiff"]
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
      "ada": "https://ada.astromat.org/metadata/"
    },
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/collection/context.jsonld"
  ],
  "@type": [
    "ada:collection",
    "http://schema.org/Collection"
  ],
  "ada:componentType": "ada:SEMEDSElementalMaps",
  "ada:memberTypes": [
    "ada:SEMEDSElementalMap"
  ],
  "ada:nFiles": 5,
  "ada:filelist": [
    {
      "ada:fileName": "map_Fe_Ka.tif",
      "ada:componentType": "ada:SEMEDSElementalMap",
      "schema:encodingFormat": [
        "image/tiff"
      ]
    },
    {
      "ada:fileName": "map_Si_Ka.tif",
      "ada:componentType": "ada:SEMEDSElementalMap",
      "schema:encodingFormat": [
        "image/tiff"
      ]
    }
  ]
}
```

#### ttl
```ttl
@prefix ada: <https://ada.astromat.org/metadata/> .
@prefix schema1: <http://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

[] a schema1:Collection,
        ada:collection ;
    ada:componentType "ada:SEMEDSElementalMaps" ;
    ada:filelist [ schema1:encodingFormat "image/tiff" ;
            ada:componentType "ada:SEMEDSElementalMap" ;
            ada:fileName "map_Fe_Ka.tif" ],
        [ schema1:encodingFormat "image/tiff" ;
            ada:componentType "ada:SEMEDSElementalMap" ;
            ada:fileName "map_Si_Ka.tif" ] ;
    ada:memberTypes "ada:SEMEDSElementalMap" ;
    ada:nFiles 5 .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: Collection Type
description: A collection can be a set of files with identical information model and
  serialization/formatting, or a heterogeneous set of files that together constitute
  a dataset (a composite dataset).
type: object
properties:
  '@type':
    type: array
    items:
      type: string
    minItems: 2
    allOf:
    - contains:
        const: ada:collection
    - contains:
        const: http://schema.org/Collection
    description: GeneralType for collections
  ada:componentType:
    type: string
    enum:
    - ada:ARGTCollection
    - ada:EAIRMSCollection
    - ada:EPMAImageCollection
    - ada:FIBSEMSegmentation
    - ada:FIBSEMVolume
    - ada:FINESSECollection
    - ada:GCCIRMSDataCollection
    - ada:GCCIRMSOrbitrapCollection
    - ada:GCMSCollection
    - ada:ICMSCollection
    - ada:LCMSCollection
    - ada:LITPolarDataCollection
    - ada:MCICPMSCollection
    - ada:NIMICollection
    - ada:NanoIRMapCollection
    - ada:NanoIRPointCollection
    - ada:NanoSIMSCollection
    - ada:NanoSIMSImageCollection
    - ada:PCDAFMCollection
    - ada:PSFDShapeFile
    - ada:QRISCalibratedCollection
    - ada:QRISRawCollection
    - ada:RITOFNGMSCollection
    - ada:SEMEDSElementalMaps
    - ada:SEMEDSPointDataCollection
    - ada:SEMImageCollection
    - ada:SIMSCollection
    - ada:SThMCollection
    - ada:TEMEDSImageCollection
    - ada:TIMSRawCollection
    - ada:TOFSIMSCollection
    - ada:VLMImageCollection
    - ada:XANESCollection
    - ada:XCTImageCollection
    - ada:XCTProjectionImageSet
    - ada:XCTSegmentationVolume
    - ada:XCTVolume
    - ada:shapefile
    - ada:shapefiles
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
    - ada:supplementalBasemap
    - ada:supplementaryImage
    - ada:worldFile
    - http://www.opengis.net/def/nil/OGC/0/missing
    description: ADA componentType for a collection, as a single string. Allowed values
      are constrained at the technique-profile level (each adaProfile's schema:hasPart
      anyOf enumerates the allowed values for that technique, either inline or via
      a $ref to a detail<Tech> schema). No enum here so that profile-specific componentTypes
      (e.g. ada:XANESCollection, ada:LIT2DDataCollection) do not require updates to
      this branch schema.
    x-jsonld-id: https://ada.astromat.org/metadata/componentType
  ada:memberTypes:
    title: Component Types
    description: List of the component types in the collection
    $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/stringArray/schema.yaml
    x-jsonld-id: https://ada.astromat.org/metadata/memberTypes
  ada:nFiles:
    type: integer
    description: Number of files in the collection, including metadata files
    x-jsonld-id: https://ada.astromat.org/metadata/nFiles
  ada:filelist:
    type: array
    items:
      type: object
      properties:
        ada:fileName:
          type: string
          description: Full path to file in container object
          x-jsonld-id: https://ada.astromat.org/metadata/fileName
        ada:fileNamePattern:
          type: string
          description: Pattern for collection members with differentiating suffix
            at '*'
          x-jsonld-id: https://ada.astromat.org/metadata/fileNamePattern
        ada:componentType:
          type: string
          description: componentType of an individual file within the collection.
            Not constrained to the collection-level enum, since a collection holds
            heterogeneous files (each carrying its own file-type componentType).
          x-jsonld-id: https://ada.astromat.org/metadata/componentType
        schema:encodingFormat:
          type: array
          items:
            type: string
          description: MIME type with extension
          x-jsonld-id: http://schema.org/encodingFormat
      oneOf:
      - required:
        - ada:fileName
      - required:
        - ada:fileNamePattern
    x-jsonld-id: https://ada.astromat.org/metadata/filelist
x-jsonld-prefixes:
  schema: http://schema.org/
  ada: https://ada.astromat.org/metadata/
x-bblocks-metadata:
  itemIdentifier: ogch.BaseSchema.collection
  register: https://amds-ldeo.github.io/geochemBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-19'

```

Links to the schema:

* YAML version: [schema.yaml](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/collection/schema.json)
* JSON version: [schema.json](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/collection/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "schema": "http://schema.org/",
    "ada": "https://ada.astromat.org/metadata/",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/collection/context.jsonld)

## Sources

* [ADA Metadata Schema v3](https://github.com/amds-ldeo/metadata)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/amds-ldeo/geochemBuildingBlocks](https://github.com/amds-ldeo/geochemBuildingBlocks)
* Path: `_sources/BaseSchema/collection`

