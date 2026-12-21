
# Image Map Type (Schema)

`ogch.BaseSchema.imageMap` *v0.1*

Spatially registered image map with pixel coordinates and component types. Defines properties: @type, acquisitionTime, componentType, channel1, channel2, channel3, illuminationType, imageType, numPixelsX, numPixelsY, spatialRegistration. Uses building blocks: detailEPMA (geochemProperties), spatialRegistration (geochemProperties).

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# Image Map Type

Describes spatially registered image maps with pixel coordinates, component type classification (including EPMA details), and spatial registration metadata. Extends the basic image type with pixel dimensions and spatial registration.

## Examples

### Image Map Type Example
A spatially registered SEM elemental map image with pixel coordinates and spatial registration.
#### json
```json
{
  "@type": ["ada:imageMap", "schema:ImageObject"],
  "ada:componentType": "ada:SEMEDSElementalMap",
  "ada:acquisitionTime": "2024-03-15T14:35:00Z",
  "ada:channel1": "Fe Ka",
  "ada:illuminationType": "Electron beam",
  "ada:imageType": "X-ray intensity map",
  "schema:width": {
    "@type": ["schema:QuantitativeValue"],
    "schema:value": 1024,
    "schema:unitText": "pixel"
  },
  "schema:height": {
    "@type": ["schema:QuantitativeValue"],
    "schema:value": 768,
    "schema:unitText": "pixel"
  },
  "ada:spatialRegistration": {
    "ada:originX": 0.0,
    "ada:originY": 0.0,
    "ada:pixelScaleX": 0.25,
    "ada:pixelScaleY": 0.25,
    "ada:pixelUnits": "micrometer",
    "ada:originLocation": "upperLeft",
    "ada:coordDef": "pixel-defined"
  }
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
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/imageMap/context.jsonld"
  ],
  "@type": [
    "ada:imageMap",
    "schema:ImageObject"
  ],
  "ada:componentType": "ada:SEMEDSElementalMap",
  "ada:acquisitionTime": "2024-03-15T14:35:00Z",
  "ada:channel1": "Fe Ka",
  "ada:illuminationType": "Electron beam",
  "ada:imageType": "X-ray intensity map",
  "schema:width": {
    "@type": [
      "schema:QuantitativeValue"
    ],
    "schema:value": 1024,
    "schema:unitText": "pixel"
  },
  "schema:height": {
    "@type": [
      "schema:QuantitativeValue"
    ],
    "schema:value": 768,
    "schema:unitText": "pixel"
  },
  "ada:spatialRegistration": {
    "ada:originX": 0.0,
    "ada:originY": 0.0,
    "ada:pixelScaleX": 0.25,
    "ada:pixelScaleY": 0.25,
    "ada:pixelUnits": "micrometer",
    "ada:originLocation": "upperLeft",
    "ada:coordDef": "pixel-defined"
  }
}
```

#### ttl
```ttl
@prefix ada: <https://ada.astromat.org/metadata/> .
@prefix schema1: <http://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

[] a schema1:ImageObject,
        ada:imageMap ;
    schema1:height [ a schema1:QuantitativeValue ;
            schema1:unitText "pixel" ;
            schema1:value 768 ] ;
    schema1:width [ a schema1:QuantitativeValue ;
            schema1:unitText "pixel" ;
            schema1:value 1024 ] ;
    ada:acquisitionTime "2024-03-15T14:35:00Z" ;
    ada:channel1 "Fe Ka" ;
    ada:componentType "ada:SEMEDSElementalMap" ;
    ada:illuminationType "Electron beam" ;
    ada:imageType "X-ray intensity map" ;
    ada:spatialRegistration [ ada:coordDef "pixel-defined" ;
            ada:originLocation "upperLeft" ;
            ada:originX 0e+00 ;
            ada:originY 0e+00 ;
            ada:pixelScaleX 2.5e-01 ;
            ada:pixelScaleY 2.5e-01 ;
            ada:pixelUnits "micrometer" ] .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: Image Map Type
description: Spatially registered image maps with pixel coordinates, component type
  classification, and spatial registration metadata.
type: object
properties:
  '@type':
    type: array
    items:
      type: string
    minItems: 2
    allOf:
    - contains:
        const: ada:imageMap
    - contains:
        const: schema:ImageObject
  ada:acquisitionTime:
    type: string
    x-jsonld-id: https://ada.astromat.org/metadata/acquisitionTime
  ada:componentType:
    type: string
    enum:
    - ada:EBSDMap
    - ada:EPMAImageMap
    - ada:LAICPMSMap
    - ada:LITAmplitudeMap
    - ada:LITPhaseMap
    - ada:LITTemperatureMap
    - ada:NanoIRMap
    - ada:SEMEBSDGrainImageMap
    - ada:SEMEDSElementalMap
    - ada:SEMEDSMap
    - ada:SEMHRCLMap
    - ada:SEMImageMap
    - ada:SLSTextureMap
    - ada:XANESImage
    - ada:basemap
    - ada:supplementalBasemap
    - ada:analysisLocation
    - ada:annotatedImage
    - ada:areaOfInterest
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
    - ada:supplementaryImage
    - ada:worldFile
    - http://www.opengis.net/def/nil/OGC/0/missing
    description: ADA componentType for an imageMap, as a single string. Allowed values
      are constrained at the technique-profile level.
    x-jsonld-id: https://ada.astromat.org/metadata/componentType
  ada:channel1:
    type: string
    x-jsonld-id: https://ada.astromat.org/metadata/channel1
  ada:channel2:
    type: string
    x-jsonld-id: https://ada.astromat.org/metadata/channel2
  ada:channel3:
    type: string
    x-jsonld-id: https://ada.astromat.org/metadata/channel3
  ada:illuminationType:
    type: string
    description: Type of illumination used to create the image.
    x-jsonld-id: https://ada.astromat.org/metadata/illuminationType
  ada:imageType:
    type: string
    description: Specifies the nature of the sample's response to the illumination.
    x-jsonld-id: https://ada.astromat.org/metadata/imageType
  schema:width:
    description: Width of the raster, in pixels.
    $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/image/schema.yaml#/$defs/PixelDimension
    x-jsonld-id: http://schema.org/width
  schema:height:
    description: Height of the raster, in pixels.
    $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/image/schema.yaml#/$defs/PixelDimension
    x-jsonld-id: http://schema.org/height
  ada:spatialRegistration:
    title: Spatial Registration
    $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/spatialRegistration/schema.yaml
    x-jsonld-id: https://ada.astromat.org/metadata/spatialRegistration
required:
- '@type'
- ada:componentType
x-jsonld-prefixes:
  schema: http://schema.org/
  ada: https://ada.astromat.org/metadata/
x-bblocks-metadata:
  itemIdentifier: ogch.BaseSchema.imageMap
  register: https://amds-ldeo.github.io/geochemBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-21'

```

Links to the schema:

* YAML version: [schema.yaml](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/imageMap/schema.json)
* JSON version: [schema.json](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/imageMap/schema.yaml)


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
[context.jsonld](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/imageMap/context.jsonld)

## Sources

* [ADA Metadata Schema v3](https://github.com/amds-ldeo/metadata)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/amds-ldeo/geochemBuildingBlocks](https://github.com/amds-ldeo/geochemBuildingBlocks)
* Path: `_sources/BaseSchema/imageMap`

