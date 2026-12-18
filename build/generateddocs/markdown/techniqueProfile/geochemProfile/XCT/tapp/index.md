
# Lab-XCT Technique-Aligned Protocol Profile (labxctTAPP) (Schema)

`ogch.techniqueProfile.geochemProfile.XCT.tapp` *v0.1*

Laboratory X-ray computed tomography (polychromatic cone-beam) extension of the base TAPP definition. Adds XCT protocol-level acquisition/processing defaults as top-level ada: properties and an ada:methodParameters vocabulary of session-adjustable parameter templates. XCT has no per-element analyte axis, so no analyteTemplate is defined. Vocabularies and parameter templates ship as separate files under vocab/ and parameterTemplates/.

[*Status*](http://www.opengis.net/def/status): Under development

## Examples

### labxctTAPP example Eckley2024
labxctTAPP instance derived from Eckley 2024 (JSC Scan Record) Bennu particle Single-volume Nikon XTH 320 NASA JSC X-FaCT.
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
  "@id": "ex:labxctTAPP-Eckley2024",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "labxct protocol — Eckley2024",
  "schema:description": "labxctTAPP instance derived from Eckley 2024 (JSC Scan Record) Bennu particle Single-volume Nikon XTH 320 NASA JSC X-FaCT (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:xRaySourceConfiguration = 180 kV transmission source; ada:beamHardeningCorrectionMethod = Hardware filter (0.25 mm Al) + software BHC preset; ada:outputDataFormatDefault = TIFF (16-bit, 928 slices).",
  "ada:targetMaterialTemplate": {
    "ada:targetMaterialDeclaration": "C-type asteroid particle (Bennu, OSIRIS-REx)",
    "ada:targetMaterialColumns": [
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
      }
    ],
    "ada:defaultTargetMaterials": []
  },
  "ada:targetFeature": "Internal structure; mineralogy (reconnaissance scan)",
  "ada:xRaySourceConfiguration": "180 kV transmission source",
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/labxctTAPP/xRayTubeAnodeMaterial",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/xRayTubeAnodeMaterial"
        }
      ],
      "schema:name": "X-ray Tube Anode Material",
      "schema:value": "Tungsten"
    },
    {
      "@id": "ada:parameter/labxctTAPP/xRayPowerDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "xRayPowerDefault",
      "schema:name": "X-ray Power",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 3.0,
      "schema:description": "3.0 W"
    },
    {
      "@id": "ada:parameter/labxctTAPP/sourceToObjectDistanceDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "sourceToObjectDistanceDefault",
      "schema:name": "Source-to-Object Distance (SOD)",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 20.39,
      "schema:description": "20.39 mm"
    },
    {
      "@id": "ada:parameter/labxctTAPP/sourceToDetectorDistanceDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "sourceToDetectorDistanceDefault",
      "schema:name": "Source-to-Detector Distance (SDD)",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 679.51,
      "schema:description": "679.51 mm"
    },
    {
      "@id": "ada:parameter/labxctTAPP/numberOfProjectionsDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "numberOfProjectionsDefault",
      "schema:name": "Number of Projections",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 4000
    },
    {
      "@id": "ada:parameter/labxctTAPP/exposureTimePerProjectionDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "exposureTimePerProjectionDefault",
      "schema:name": "Exposure Time per Projection",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 4.0,
      "schema:description": "4.00 s"
    },
    {
      "@id": "ada:parameter/labxctTAPP/framesAveragedPerProjectionDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "framesAveragedPerProjectionDefault",
      "schema:name": "Frames Averaged per Projection",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 1,
      "schema:description": "1 frame"
    },
    {
      "@id": "ada:parameter/labxctTAPP/detectorBinningDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "detectorBinningDefault",
      "schema:name": "Detector Binning",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "1×1 (no binning)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/rotationModeDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "rotationModeDefault",
      "schema:name": "Rotation Mode",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Continuous rotation"
    },
    {
      "@id": "ada:parameter/labxctTAPP/beamHardeningCorrectionParameterDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "beamHardeningCorrectionParameterDefault",
      "schema:name": "Beam Hardening Correction Parameter",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Preset 4"
    },
    {
      "@id": "ada:parameter/labxctTAPP/outputBitDepthDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "outputBitDepthDefault",
      "schema:name": "Output Bit Depth",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "N/A"
    },
    {
      "@id": "ada:parameter/labxctTAPP/detectorGainDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "detectorGainDefault",
      "schema:name": "Detector Gain",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 12.0,
      "schema:description": "12.0 dB — scan record, 'Gain (dB): 12.0'"
    }
  ],
  "schema:instrument": [
    {
      "ada:toolRole": "dataReduction",
      "schema:name": "Nikon CTPro3D v5.4",
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    },
    {
      "schema:additionalType": [
        "XCT",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "ada:acceleratingVoltageDefault": "110 kV",
      "ada:tubeCurrentDefault": "27 µA",
      "ada:xRayPreFilterDefault": "0.25 mm aluminum",
      "ada:voxelSizeDefault": "6.00 µm",
      "schema:manufacturer": {
        "schema:name": "Nikon",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Nikon XT H 320",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "@id": "ex:labxctTAPP-Eckley2024/instrument/XCT"
    }
  ],
  "schema:actionProcess": {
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
      },
      {
        "schema:name": "Data processing",
        "schema:additionalProperty": [
          {
            "@id": "ada:parameter/labxctTAPP/flatFieldCorrectionDefault",
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:valueName": "flatFieldCorrectionDefault",
            "schema:name": "Flat Field Correction",
            "ada:dataType": "string",
            "ada:fieldScope": "session",
            "schema:defaultValue": "Flux normalization: no"
          }
        ],
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 2
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Lab-XCT analytical workflow"
  },
  "ada:beamHardeningCorrectionMethod": "Hardware filter (0.25 mm Al) + software BHC preset",
  "ada:outputDataFormatDefault": "TIFF (16-bit, 928 slices)",
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:termCode": "Lab XCT",
      "schema:name": "Lab XCT"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "NASA JSC Astromaterials X-FaCT Lab"
  },
  "ada:samplingUnitType": "Whole sample (single allocated Bennu particle; 928 slices)",
  "ada:analyticalMode": [
    "Single-volume"
  ],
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
  "ada:applicableSampleDimensionRange": "no value available: ada:applicableSampleDimensionRange",
  "ada:detectorType": "missing",
  "ada:minimumSubVolumeOverlap": -9999,
  "ada:reconstructionAlgorithm": "missing",
  "ada:samplingUnitSelectionCriteriaDefault": "no value available: ada:samplingUnitSelectionCriteriaDefault",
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
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/XCT/tapp/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ada": "https://ada.astromat.org/metadata/",
      "ex": "https://example.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "prov": "http://www.w3.org/ns/prov#"
    }
  ],
  "@id": "ex:labxctTAPP-Eckley2024",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "labxct protocol \u2014 Eckley2024",
  "schema:description": "labxctTAPP instance derived from Eckley 2024 (JSC Scan Record) Bennu particle Single-volume Nikon XTH 320 NASA JSC X-FaCT (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:xRaySourceConfiguration = 180 kV transmission source; ada:beamHardeningCorrectionMethod = Hardware filter (0.25 mm Al) + software BHC preset; ada:outputDataFormatDefault = TIFF (16-bit, 928 slices).",
  "ada:targetMaterialTemplate": {
    "ada:targetMaterialDeclaration": "C-type asteroid particle (Bennu, OSIRIS-REx)",
    "ada:targetMaterialColumns": [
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
      }
    ],
    "ada:defaultTargetMaterials": []
  },
  "ada:targetFeature": "Internal structure; mineralogy (reconnaissance scan)",
  "ada:xRaySourceConfiguration": "180 kV transmission source",
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/labxctTAPP/xRayTubeAnodeMaterial",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/xRayTubeAnodeMaterial"
        }
      ],
      "schema:name": "X-ray Tube Anode Material",
      "schema:value": "Tungsten"
    },
    {
      "@id": "ada:parameter/labxctTAPP/xRayPowerDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "xRayPowerDefault",
      "schema:name": "X-ray Power",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 3.0,
      "schema:description": "3.0 W"
    },
    {
      "@id": "ada:parameter/labxctTAPP/sourceToObjectDistanceDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "sourceToObjectDistanceDefault",
      "schema:name": "Source-to-Object Distance (SOD)",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 20.39,
      "schema:description": "20.39 mm"
    },
    {
      "@id": "ada:parameter/labxctTAPP/sourceToDetectorDistanceDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "sourceToDetectorDistanceDefault",
      "schema:name": "Source-to-Detector Distance (SDD)",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 679.51,
      "schema:description": "679.51 mm"
    },
    {
      "@id": "ada:parameter/labxctTAPP/numberOfProjectionsDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "numberOfProjectionsDefault",
      "schema:name": "Number of Projections",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 4000
    },
    {
      "@id": "ada:parameter/labxctTAPP/exposureTimePerProjectionDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "exposureTimePerProjectionDefault",
      "schema:name": "Exposure Time per Projection",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 4.0,
      "schema:description": "4.00 s"
    },
    {
      "@id": "ada:parameter/labxctTAPP/framesAveragedPerProjectionDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "framesAveragedPerProjectionDefault",
      "schema:name": "Frames Averaged per Projection",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 1,
      "schema:description": "1 frame"
    },
    {
      "@id": "ada:parameter/labxctTAPP/detectorBinningDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "detectorBinningDefault",
      "schema:name": "Detector Binning",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "1\u00d71 (no binning)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/rotationModeDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "rotationModeDefault",
      "schema:name": "Rotation Mode",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Continuous rotation"
    },
    {
      "@id": "ada:parameter/labxctTAPP/beamHardeningCorrectionParameterDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "beamHardeningCorrectionParameterDefault",
      "schema:name": "Beam Hardening Correction Parameter",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Preset 4"
    },
    {
      "@id": "ada:parameter/labxctTAPP/outputBitDepthDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "outputBitDepthDefault",
      "schema:name": "Output Bit Depth",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "N/A"
    },
    {
      "@id": "ada:parameter/labxctTAPP/detectorGainDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "detectorGainDefault",
      "schema:name": "Detector Gain",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 12.0,
      "schema:description": "12.0 dB \u2014 scan record, 'Gain (dB): 12.0'"
    }
  ],
  "schema:instrument": [
    {
      "ada:toolRole": "dataReduction",
      "schema:name": "Nikon CTPro3D v5.4",
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    },
    {
      "schema:additionalType": [
        "XCT",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "ada:acceleratingVoltageDefault": "110 kV",
      "ada:tubeCurrentDefault": "27 \u00b5A",
      "ada:xRayPreFilterDefault": "0.25 mm aluminum",
      "ada:voxelSizeDefault": "6.00 \u00b5m",
      "schema:manufacturer": {
        "schema:name": "Nikon",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Nikon XT H 320",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "@id": "ex:labxctTAPP-Eckley2024/instrument/XCT"
    }
  ],
  "schema:actionProcess": {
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
      },
      {
        "schema:name": "Data processing",
        "schema:additionalProperty": [
          {
            "@id": "ada:parameter/labxctTAPP/flatFieldCorrectionDefault",
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:valueName": "flatFieldCorrectionDefault",
            "schema:name": "Flat Field Correction",
            "ada:dataType": "string",
            "ada:fieldScope": "session",
            "schema:defaultValue": "Flux normalization: no"
          }
        ],
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 2
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Lab-XCT analytical workflow"
  },
  "ada:beamHardeningCorrectionMethod": "Hardware filter (0.25 mm Al) + software BHC preset",
  "ada:outputDataFormatDefault": "TIFF (16-bit, 928 slices)",
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:termCode": "Lab XCT",
      "schema:name": "Lab XCT"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "NASA JSC Astromaterials X-FaCT Lab"
  },
  "ada:samplingUnitType": "Whole sample (single allocated Bennu particle; 928 slices)",
  "ada:analyticalMode": [
    "Single-volume"
  ],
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
  "ada:applicableSampleDimensionRange": "no value available: ada:applicableSampleDimensionRange",
  "ada:detectorType": "missing",
  "ada:minimumSubVolumeOverlap": -9999,
  "ada:reconstructionAlgorithm": "missing",
  "ada:samplingUnitSelectionCriteriaDefault": "no value available: ada:samplingUnitSelectionCriteriaDefault",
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

ex:labxctTAPP-Eckley2024 a schema1:Action,
        schema1:HowTo,
        prov:Plan,
        ada:TAPPDefinition,
        bios:LabProtocol ;
    schema1:actionProcess [ a schema1:HowTo ;
            schema1:name "Lab-XCT analytical workflow" ;
            schema1:step [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/labxctTAPP/flatFieldCorrectionDefault> ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:name "Data processing" ;
                    schema1:position 2 ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "no value available: schema:description" ;
                    schema1:name "Sample preparation" ;
                    schema1:position 1 ] ] ;
    schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/labxctTAPP/beamHardeningCorrectionParameterDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorBinningDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorGainDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/exposureTimePerProjectionDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/framesAveragedPerProjectionDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/numberOfProjectionsDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/outputBitDepthDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/rotationModeDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/sourceToDetectorDistanceDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/sourceToObjectDistanceDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayPowerDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayTubeAnodeMaterial> ;
    schema1:datePublished "no value available: schema:datePublished" ;
    schema1:description "labxctTAPP instance derived from Eckley 2024 (JSC Scan Record) Bennu particle Single-volume Nikon XTH 320 NASA JSC X-FaCT (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:xRaySourceConfiguration = 180 kV transmission source; ada:beamHardeningCorrectionMethod = Hardware filter (0.25 mm Al) + software BHC preset; ada:outputDataFormatDefault = TIFF (16-bit, 928 slices)." ;
    schema1:instrument [ a schema1:SoftwareApplication ;
            schema1:additionalType <https://www.wikidata.org/entity/Q7397> ;
            schema1:name "Nikon CTPro3D v5.4" ;
            ada:toolRole "dataReduction" ],
        <https://example.org/labxctTAPP-Eckley2024/instrument/XCT> ;
    schema1:location [ a schema1:Place ;
            schema1:name "NASA JSC Astromaterials X-FaCT Lab" ] ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:name "Lab XCT" ;
            schema1:termCode "Lab XCT" ] ;
    schema1:name "labxct protocol — Eckley2024" ;
    ada:analyticalMode "Single-volume" ;
    ada:applicableSampleDimensionRange "no value available: ada:applicableSampleDimensionRange" ;
    ada:beamHardeningCorrectionMethod "Hardware filter (0.25 mm Al) + software BHC preset" ;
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
    ada:detectorType "missing" ;
    ada:minimumSubVolumeOverlap -9999 ;
    ada:outputDataFormatDefault "TIFF (16-bit, 928 slices)" ;
    ada:reconstructionAlgorithm "missing" ;
    ada:samplingUnitSelectionCriteriaDefault "no value available: ada:samplingUnitSelectionCriteriaDefault" ;
    ada:samplingUnitType "Whole sample (single allocated Bennu particle; 928 slices)" ;
    ada:targetFeature "Internal structure; mineralogy (reconnaissance scan)" ;
    ada:targetMaterialTemplate [ ada:targetMaterialColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "targetMaterial" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ;
            ada:targetMaterialDeclaration "C-type asteroid particle (Bennu, OSIRIS-REx)" ] ;
    ada:xRaySourceConfiguration "180 kV transmission source" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/beamHardeningCorrectionParameterDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Preset 4" ;
    schema1:name "Beam Hardening Correction Parameter" ;
    schema1:valueName "beamHardeningCorrectionParameterDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorBinningDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "1×1 (no binning)" ;
    schema1:name "Detector Binning" ;
    schema1:valueName "detectorBinningDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorGainDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 1.2e+01 ;
    schema1:description "12.0 dB — scan record, 'Gain (dB): 12.0'" ;
    schema1:name "Detector Gain" ;
    schema1:valueName "detectorGainDefault" ;
    ada:dataType "number" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/exposureTimePerProjectionDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 4e+00 ;
    schema1:description "4.00 s" ;
    schema1:name "Exposure Time per Projection" ;
    schema1:valueName "exposureTimePerProjectionDefault" ;
    ada:dataType "number" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/flatFieldCorrectionDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Flux normalization: no" ;
    schema1:name "Flat Field Correction" ;
    schema1:valueName "flatFieldCorrectionDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/framesAveragedPerProjectionDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 1 ;
    schema1:description "1 frame" ;
    schema1:name "Frames Averaged per Projection" ;
    schema1:valueName "framesAveragedPerProjectionDefault" ;
    ada:dataType "integer" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/numberOfProjectionsDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 4000 ;
    schema1:name "Number of Projections" ;
    schema1:valueName "numberOfProjectionsDefault" ;
    ada:dataType "integer" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/outputBitDepthDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "N/A" ;
    schema1:name "Output Bit Depth" ;
    schema1:valueName "outputBitDepthDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/rotationModeDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Continuous rotation" ;
    schema1:name "Rotation Mode" ;
    schema1:valueName "rotationModeDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/sourceToDetectorDistanceDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 6.7951e+02 ;
    schema1:description "679.51 mm" ;
    schema1:name "Source-to-Detector Distance (SDD)" ;
    schema1:valueName "sourceToDetectorDistanceDefault" ;
    ada:dataType "number" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/sourceToObjectDistanceDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 2.039e+01 ;
    schema1:description "20.39 mm" ;
    schema1:name "Source-to-Object Distance (SOD)" ;
    schema1:valueName "sourceToObjectDistanceDefault" ;
    ada:dataType "number" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayPowerDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 3e+00 ;
    schema1:description "3.0 W" ;
    schema1:name "X-ray Power" ;
    schema1:valueName "xRayPowerDefault" ;
    ada:dataType "number" ;
    ada:fieldScope "session" .

<https://example.org/labxctTAPP-Eckley2024/instrument/XCT> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "XCT" ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "Nikon" ] ;
    schema1:model [ a schema1:ProductModel ;
            schema1:name "Nikon XT H 320" ] ;
    schema1:name "no value available: schema:name" ;
    ada:acceleratingVoltageDefault "110 kV" ;
    ada:tubeCurrentDefault "27 µA" ;
    ada:voxelSizeDefault "6.00 µm" ;
    ada:xRayPreFilterDefault "0.25 mm aluminum" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayTubeAnodeMaterial> a schema1:PropertyValue ;
    schema1:name "X-ray Tube Anode Material" ;
    schema1:propertyID <https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayTubeAnodeMaterial> ;
    schema1:value "Tungsten" .


```


### labxctTAPP example Genge2025
labxctTAPP instance derived from Genge et al. 2025 (Nat. Commun.) Ryugu particle (A0180) Single-volume Zeiss Versa Not stated.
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
  "@id": "ex:labxctTAPP-Genge2025",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "labxct protocol — Genge2025",
  "schema:description": "labxctTAPP instance derived from Genge et al. 2025 (Nat. Commun.) Ryugu particle (A0180) Single-volume Zeiss Versa Not stated (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:detectorType = 2000 × 2000 CCD plane (16-bit); ada:beamHardeningCorrectionMethod = Hardware filter (LE4 inbuilt).",
  "ada:targetMaterialTemplate": {
    "ada:targetMaterialDeclaration": "C-type asteroid particle (Ryugu, Hayabusa2)",
    "ada:targetMaterialColumns": [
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
      }
    ],
    "ada:defaultTargetMaterials": []
  },
  "ada:targetFeature": "Microchondrules (SSOs); 3D volume fraction",
  "schema:object": [
    {
      "schema:additionalType": [
        {
          "@id": "https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample"
        }
      ],
      "schema:additionalProperty": [
        {
          "@id": "ada:parameter/labxctTAPP/sampleDimensionsDefault",
          "@type": [
            "schema:PropertyValueSpecification"
          ],
          "schema:valueName": "sampleDimensionsDefault",
          "schema:name": "Sample Dimensions (L × W × H)",
          "ada:dataType": "string",
          "ada:fieldScope": "session",
          "schema:defaultValue": "1.592 × 0.756 × 0.985 mm"
        },
        {
          "@id": "ada:parameter/module/SamplingUnitSelection/preAnalysisImagingAndScreeningDefault",
          "@type": [
            "schema:PropertyValueSpecification"
          ],
          "schema:valueName": "preAnalysisImagingAndScreeningDefault",
          "schema:name": "Pre-Analysis Imaging and Screening",
          "ada:dataType": "string",
          "ada:fieldScope": "session",
          "schema:defaultValue": "Optical microscopy — morphological inspection of the sample exterior through the container window with the CLOXS digital optical microscope system on automated digital sample stages at JAXA/ISAS, before the sample was decanted for nano-XCT"
        }
      ],
      "@type": [
        "schema:Thing"
      ]
    }
  ],
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/labxctTAPP/sampleMountingMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "sampleMountingMethodDefault",
      "schema:name": "Sample Mounting Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Mounted in pipette tips"
    },
    {
      "@id": "ada:parameter/labxctTAPP/xRayTubeAnodeMaterial",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/xRayTubeAnodeMaterial"
        }
      ],
      "schema:name": "X-ray Tube Anode Material",
      "schema:value": "Tungsten"
    },
    {
      "@id": "ada:parameter/labxctTAPP/detectorArraySize",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/detectorArraySize"
        }
      ],
      "schema:name": "Detector Array Size",
      "schema:value": "2000 × 2000 pixels"
    },
    {
      "@id": "ada:parameter/labxctTAPP/opticalObjective",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/opticalObjective"
        }
      ],
      "schema:name": "Optical Objective",
      "schema:value": "4× objective lens"
    },
    {
      "@id": "ada:parameter/labxctTAPP/rotationRangeDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "rotationRangeDefault",
      "schema:name": "Rotation Range",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 360,
      "schema:description": "360°"
    },
    {
      "@id": "ada:parameter/labxctTAPP/numberOfProjectionsDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "numberOfProjectionsDefault",
      "schema:name": "Number of Projections",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 2401
    },
    {
      "@id": "ada:parameter/labxctTAPP/exposureTimePerProjectionDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "exposureTimePerProjectionDefault",
      "schema:name": "Exposure Time per Projection",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 33,
      "schema:description": "33 s (A0180-A); 28 s (A0180-B)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/detectorBinningDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "detectorBinningDefault",
      "schema:name": "Detector Binning",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "1×1 (no binning)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationMethodDefault",
      "schema:name": "Segmentation Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "ImageJ threshold-based; TANGO plugin for 3D object detection"
    },
    {
      "@id": "ada:parameter/labxctTAPP/phaseIdentificationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "phaseIdentificationMethodDefault",
      "schema:name": "Phase Identification Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Sulphide rims of SSOs identified by bright contrast; silicate glass by contrast relative to matrix"
    },
    {
      "@id": "ada:parameter/labxctTAPP/outputBitDepthDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "outputBitDepthDefault",
      "schema:name": "Output Bit Depth",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "N/A"
    },
    {
      "@id": "ada:parameter/labxctTAPP/partialVolumeEffectCriteriaDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "partialVolumeEffectCriteriaDefault",
      "schema:name": "Partial Volume Effect Criteria",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "SSOs ≥ 5.4 µm identified (implicit: features ≥ voxel size = 0.625 µm); sulphide rims ≥ 1 voxel required for detection"
    }
  ],
  "ada:detectorType": "2000 × 2000 CCD plane (16-bit)",
  "schema:instrument": [
    {
      "ada:toolRole": "dataReduction",
      "schema:name": "ImageJ + TANGO plugin (Ollion et al. 2013)",
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    },
    {
      "schema:additionalType": [
        "XCT",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "ada:acceleratingVoltageDefault": "90 kV",
      "ada:tubeCurrentDefault": "89 µA",
      "ada:xRayPreFilterDefault": "Inbuilt LE4 filter (beam hardening reduction)",
      "ada:voxelSizeDefault": "0.625 µm (A0180-A); 0.672 µm (A0180-B)",
      "schema:manufacturer": {
        "schema:name": "Zeiss",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Zeiss Versa (model not specified)",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "@id": "ex:labxctTAPP-Genge2025/instrument/XCT"
    }
  ],
  "ada:beamHardeningCorrectionMethod": "Hardware filter (LE4 inbuilt)",
  "ada:reportedPropertyTemplate": {
    "ada:reportedPropertyDeclaration": "microchondrule and sulphide-silicate object diameter (µm); shape factor; object abundance; particle volume — Microchondrule / sulphide-silicate object diameter (um) and shape factor; object abundance; particle volume",
    "ada:defaultReportedProperties": [
      "microchondrule and sulphide-silicate object diameter (µm)",
      "shape factor",
      "object abundance",
      "particle volume"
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
      "schema:termCode": "Lab XCT (nano-CT)",
      "schema:name": "Lab XCT (nano-CT)"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "Not stated"
  },
  "schema:relatedLink": [
    {
      "schema:linkRelationship": "coupledTechnique",
      "schema:target": {
        "schema:name": "SEM (post-XCT polished sections)",
        "schema:description": "Serial polished sections cut post-XCT; SEM imaging"
      },
      "@type": [
        "schema:CreativeWork"
      ],
      "schema:url": "http://www.opengis.net/def/nil/OGC/0/missing"
    }
  ],
  "ada:samplingUnitType": "Sub-volume > Grain (sub-samples A0180-A and A0180-B; size and shape factor reported per microchondrule / sulphide-silicate object)",
  "ada:analyticalMode": [
    "Single-volume"
  ],
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:description": "Bulk specimen or fragment — \"The sample was decanted for Nano-XCT. During the mounting process the sample split into two along fractures (parts A and B)\" (p.7); resin embedding and polishing followed XCT (\"After nano-XCT analysis the sample was embedded in a Specifix resin\", p.7)",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 2
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Lab-XCT analytical workflow"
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
  "ada:applicableSampleDimensionRange": "no value available: ada:applicableSampleDimensionRange",
  "ada:minimumSubVolumeOverlap": -9999,
  "ada:outputDataFormatDefault": "missing",
  "ada:reconstructionAlgorithm": "missing",
  "ada:samplingUnitSelectionCriteriaDefault": "no value available: ada:samplingUnitSelectionCriteriaDefault",
  "ada:xRaySourceConfiguration": "missing",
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
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/XCT/tapp/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ada": "https://ada.astromat.org/metadata/",
      "ex": "https://example.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "prov": "http://www.w3.org/ns/prov#"
    }
  ],
  "@id": "ex:labxctTAPP-Genge2025",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "labxct protocol \u2014 Genge2025",
  "schema:description": "labxctTAPP instance derived from Genge et al. 2025 (Nat. Commun.) Ryugu particle (A0180) Single-volume Zeiss Versa Not stated (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:detectorType = 2000 \u00d7 2000 CCD plane (16-bit); ada:beamHardeningCorrectionMethod = Hardware filter (LE4 inbuilt).",
  "ada:targetMaterialTemplate": {
    "ada:targetMaterialDeclaration": "C-type asteroid particle (Ryugu, Hayabusa2)",
    "ada:targetMaterialColumns": [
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
      }
    ],
    "ada:defaultTargetMaterials": []
  },
  "ada:targetFeature": "Microchondrules (SSOs); 3D volume fraction",
  "schema:object": [
    {
      "schema:additionalType": [
        {
          "@id": "https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample"
        }
      ],
      "schema:additionalProperty": [
        {
          "@id": "ada:parameter/labxctTAPP/sampleDimensionsDefault",
          "@type": [
            "schema:PropertyValueSpecification"
          ],
          "schema:valueName": "sampleDimensionsDefault",
          "schema:name": "Sample Dimensions (L \u00d7 W \u00d7 H)",
          "ada:dataType": "string",
          "ada:fieldScope": "session",
          "schema:defaultValue": "1.592 \u00d7 0.756 \u00d7 0.985 mm"
        },
        {
          "@id": "ada:parameter/module/SamplingUnitSelection/preAnalysisImagingAndScreeningDefault",
          "@type": [
            "schema:PropertyValueSpecification"
          ],
          "schema:valueName": "preAnalysisImagingAndScreeningDefault",
          "schema:name": "Pre-Analysis Imaging and Screening",
          "ada:dataType": "string",
          "ada:fieldScope": "session",
          "schema:defaultValue": "Optical microscopy \u2014 morphological inspection of the sample exterior through the container window with the CLOXS digital optical microscope system on automated digital sample stages at JAXA/ISAS, before the sample was decanted for nano-XCT"
        }
      ],
      "@type": [
        "schema:Thing"
      ]
    }
  ],
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/labxctTAPP/sampleMountingMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "sampleMountingMethodDefault",
      "schema:name": "Sample Mounting Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Mounted in pipette tips"
    },
    {
      "@id": "ada:parameter/labxctTAPP/xRayTubeAnodeMaterial",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/xRayTubeAnodeMaterial"
        }
      ],
      "schema:name": "X-ray Tube Anode Material",
      "schema:value": "Tungsten"
    },
    {
      "@id": "ada:parameter/labxctTAPP/detectorArraySize",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/detectorArraySize"
        }
      ],
      "schema:name": "Detector Array Size",
      "schema:value": "2000 \u00d7 2000 pixels"
    },
    {
      "@id": "ada:parameter/labxctTAPP/opticalObjective",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/opticalObjective"
        }
      ],
      "schema:name": "Optical Objective",
      "schema:value": "4\u00d7 objective lens"
    },
    {
      "@id": "ada:parameter/labxctTAPP/rotationRangeDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "rotationRangeDefault",
      "schema:name": "Rotation Range",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 360,
      "schema:description": "360\u00b0"
    },
    {
      "@id": "ada:parameter/labxctTAPP/numberOfProjectionsDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "numberOfProjectionsDefault",
      "schema:name": "Number of Projections",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 2401
    },
    {
      "@id": "ada:parameter/labxctTAPP/exposureTimePerProjectionDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "exposureTimePerProjectionDefault",
      "schema:name": "Exposure Time per Projection",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 33,
      "schema:description": "33 s (A0180-A); 28 s (A0180-B)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/detectorBinningDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "detectorBinningDefault",
      "schema:name": "Detector Binning",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "1\u00d71 (no binning)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationMethodDefault",
      "schema:name": "Segmentation Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "ImageJ threshold-based; TANGO plugin for 3D object detection"
    },
    {
      "@id": "ada:parameter/labxctTAPP/phaseIdentificationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "phaseIdentificationMethodDefault",
      "schema:name": "Phase Identification Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Sulphide rims of SSOs identified by bright contrast; silicate glass by contrast relative to matrix"
    },
    {
      "@id": "ada:parameter/labxctTAPP/outputBitDepthDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "outputBitDepthDefault",
      "schema:name": "Output Bit Depth",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "N/A"
    },
    {
      "@id": "ada:parameter/labxctTAPP/partialVolumeEffectCriteriaDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "partialVolumeEffectCriteriaDefault",
      "schema:name": "Partial Volume Effect Criteria",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "SSOs \u2265 5.4 \u00b5m identified (implicit: features \u2265 voxel size = 0.625 \u00b5m); sulphide rims \u2265 1 voxel required for detection"
    }
  ],
  "ada:detectorType": "2000 \u00d7 2000 CCD plane (16-bit)",
  "schema:instrument": [
    {
      "ada:toolRole": "dataReduction",
      "schema:name": "ImageJ + TANGO plugin (Ollion et al. 2013)",
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    },
    {
      "schema:additionalType": [
        "XCT",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "ada:acceleratingVoltageDefault": "90 kV",
      "ada:tubeCurrentDefault": "89 \u00b5A",
      "ada:xRayPreFilterDefault": "Inbuilt LE4 filter (beam hardening reduction)",
      "ada:voxelSizeDefault": "0.625 \u00b5m (A0180-A); 0.672 \u00b5m (A0180-B)",
      "schema:manufacturer": {
        "schema:name": "Zeiss",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Zeiss Versa (model not specified)",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "@id": "ex:labxctTAPP-Genge2025/instrument/XCT"
    }
  ],
  "ada:beamHardeningCorrectionMethod": "Hardware filter (LE4 inbuilt)",
  "ada:reportedPropertyTemplate": {
    "ada:reportedPropertyDeclaration": "microchondrule and sulphide-silicate object diameter (\u00b5m); shape factor; object abundance; particle volume \u2014 Microchondrule / sulphide-silicate object diameter (um) and shape factor; object abundance; particle volume",
    "ada:defaultReportedProperties": [
      "microchondrule and sulphide-silicate object diameter (\u00b5m)",
      "shape factor",
      "object abundance",
      "particle volume"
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
      "schema:termCode": "Lab XCT (nano-CT)",
      "schema:name": "Lab XCT (nano-CT)"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "Not stated"
  },
  "schema:relatedLink": [
    {
      "schema:linkRelationship": "coupledTechnique",
      "schema:target": {
        "schema:name": "SEM (post-XCT polished sections)",
        "schema:description": "Serial polished sections cut post-XCT; SEM imaging"
      },
      "@type": [
        "schema:CreativeWork"
      ],
      "schema:url": "http://www.opengis.net/def/nil/OGC/0/missing"
    }
  ],
  "ada:samplingUnitType": "Sub-volume > Grain (sub-samples A0180-A and A0180-B; size and shape factor reported per microchondrule / sulphide-silicate object)",
  "ada:analyticalMode": [
    "Single-volume"
  ],
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:description": "Bulk specimen or fragment \u2014 \"The sample was decanted for Nano-XCT. During the mounting process the sample split into two along fractures (parts A and B)\" (p.7); resin embedding and polishing followed XCT (\"After nano-XCT analysis the sample was embedded in a Specifix resin\", p.7)",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 2
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Lab-XCT analytical workflow"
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
  "ada:applicableSampleDimensionRange": "no value available: ada:applicableSampleDimensionRange",
  "ada:minimumSubVolumeOverlap": -9999,
  "ada:outputDataFormatDefault": "missing",
  "ada:reconstructionAlgorithm": "missing",
  "ada:samplingUnitSelectionCriteriaDefault": "no value available: ada:samplingUnitSelectionCriteriaDefault",
  "ada:xRaySourceConfiguration": "missing",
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

ex:labxctTAPP-Genge2025 a schema1:Action,
        schema1:HowTo,
        prov:Plan,
        ada:TAPPDefinition,
        bios:LabProtocol ;
    schema1:actionProcess [ a schema1:HowTo ;
            schema1:name "Lab-XCT analytical workflow" ;
            schema1:step [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "Bulk specimen or fragment — \"The sample was decanted for Nano-XCT. During the mounting process the sample split into two along fractures (parts A and B)\" (p.7); resin embedding and polishing followed XCT (\"After nano-XCT analysis the sample was embedded in a Specifix resin\", p.7)" ;
                    schema1:name "Sample preparation" ;
                    schema1:position 1 ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:name "Data processing" ;
                    schema1:position 2 ] ] ;
    schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorArraySize>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorBinningDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/exposureTimePerProjectionDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/numberOfProjectionsDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/opticalObjective>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/outputBitDepthDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/partialVolumeEffectCriteriaDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/phaseIdentificationMethodDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/rotationRangeDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleMountingMethodDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationMethodDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayTubeAnodeMaterial> ;
    schema1:datePublished "no value available: schema:datePublished" ;
    schema1:description "labxctTAPP instance derived from Genge et al. 2025 (Nat. Commun.) Ryugu particle (A0180) Single-volume Zeiss Versa Not stated (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:detectorType = 2000 × 2000 CCD plane (16-bit); ada:beamHardeningCorrectionMethod = Hardware filter (LE4 inbuilt)." ;
    schema1:instrument [ a schema1:SoftwareApplication ;
            schema1:additionalType <https://www.wikidata.org/entity/Q7397> ;
            schema1:name "ImageJ + TANGO plugin (Ollion et al. 2013)" ;
            ada:toolRole "dataReduction" ],
        <https://example.org/labxctTAPP-Genge2025/instrument/XCT> ;
    schema1:location [ a schema1:Place ;
            schema1:name "Not stated" ] ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:name "Lab XCT (nano-CT)" ;
            schema1:termCode "Lab XCT (nano-CT)" ] ;
    schema1:name "labxct protocol — Genge2025" ;
    schema1:object [ a schema1:Thing ;
            schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleDimensionsDefault>,
                <https://ada.astromat.org/metadata/parameter/module/SamplingUnitSelection/preAnalysisImagingAndScreeningDefault> ;
            schema1:additionalType <https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample> ] ;
    schema1:relatedLink [ a schema1:CreativeWork ;
            schema1:linkRelationship "coupledTechnique" ;
            schema1:target [ schema1:description "Serial polished sections cut post-XCT; SEM imaging" ;
                    schema1:name "SEM (post-XCT polished sections)" ] ;
            schema1:url "http://www.opengis.net/def/nil/OGC/0/missing" ] ;
    schema1:variableMeasured [ schema1:defaultValue "no value available: schema:defaultValue" ;
            schema1:name "Calibration Factor and Determination Method" ] ;
    ada:analyticalMode "Single-volume" ;
    ada:applicableSampleDimensionRange "no value available: ada:applicableSampleDimensionRange" ;
    ada:beamHardeningCorrectionMethod "Hardware filter (LE4 inbuilt)" ;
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
    ada:detectorType "2000 × 2000 CCD plane (16-bit)" ;
    ada:minimumSubVolumeOverlap -9999 ;
    ada:outputDataFormatDefault "missing" ;
    ada:reconstructionAlgorithm "missing" ;
    ada:reportedPropertyTemplate [ ada:defaultReportedProperties "microchondrule and sulphide-silicate object diameter (µm)",
                "object abundance",
                "particle volume",
                "shape factor" ;
            ada:reportedPropertyColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "reportedProperty" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ;
            ada:reportedPropertyDeclaration "microchondrule and sulphide-silicate object diameter (µm); shape factor; object abundance; particle volume — Microchondrule / sulphide-silicate object diameter (um) and shape factor; object abundance; particle volume" ] ;
    ada:samplingUnitSelectionCriteriaDefault "no value available: ada:samplingUnitSelectionCriteriaDefault" ;
    ada:samplingUnitType "Sub-volume > Grain (sub-samples A0180-A and A0180-B; size and shape factor reported per microchondrule / sulphide-silicate object)" ;
    ada:targetFeature "Microchondrules (SSOs); 3D volume fraction" ;
    ada:targetMaterialTemplate [ ada:targetMaterialColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "targetMaterial" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ;
            ada:targetMaterialDeclaration "C-type asteroid particle (Ryugu, Hayabusa2)" ] ;
    ada:xRaySourceConfiguration "missing" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorBinningDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "1×1 (no binning)" ;
    schema1:name "Detector Binning" ;
    schema1:valueName "detectorBinningDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/exposureTimePerProjectionDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 33 ;
    schema1:description "33 s (A0180-A); 28 s (A0180-B)" ;
    schema1:name "Exposure Time per Projection" ;
    schema1:valueName "exposureTimePerProjectionDefault" ;
    ada:dataType "number" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/numberOfProjectionsDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 2401 ;
    schema1:name "Number of Projections" ;
    schema1:valueName "numberOfProjectionsDefault" ;
    ada:dataType "integer" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/outputBitDepthDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "N/A" ;
    schema1:name "Output Bit Depth" ;
    schema1:valueName "outputBitDepthDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/partialVolumeEffectCriteriaDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "SSOs ≥ 5.4 µm identified (implicit: features ≥ voxel size = 0.625 µm); sulphide rims ≥ 1 voxel required for detection" ;
    schema1:name "Partial Volume Effect Criteria" ;
    schema1:valueName "partialVolumeEffectCriteriaDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/phaseIdentificationMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Sulphide rims of SSOs identified by bright contrast; silicate glass by contrast relative to matrix" ;
    schema1:name "Phase Identification Method" ;
    schema1:valueName "phaseIdentificationMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/rotationRangeDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 360 ;
    schema1:description "360°" ;
    schema1:name "Rotation Range" ;
    schema1:valueName "rotationRangeDefault" ;
    ada:dataType "number" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleDimensionsDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "1.592 × 0.756 × 0.985 mm" ;
    schema1:name "Sample Dimensions (L × W × H)" ;
    schema1:valueName "sampleDimensionsDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleMountingMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Mounted in pipette tips" ;
    schema1:name "Sample Mounting Method" ;
    schema1:valueName "sampleMountingMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "ImageJ threshold-based; TANGO plugin for 3D object detection" ;
    schema1:name "Segmentation Method" ;
    schema1:valueName "segmentationMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/module/SamplingUnitSelection/preAnalysisImagingAndScreeningDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Optical microscopy — morphological inspection of the sample exterior through the container window with the CLOXS digital optical microscope system on automated digital sample stages at JAXA/ISAS, before the sample was decanted for nano-XCT" ;
    schema1:name "Pre-Analysis Imaging and Screening" ;
    schema1:valueName "preAnalysisImagingAndScreeningDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://example.org/labxctTAPP-Genge2025/instrument/XCT> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "XCT" ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "Zeiss" ] ;
    schema1:model [ a schema1:ProductModel ;
            schema1:name "Zeiss Versa (model not specified)" ] ;
    schema1:name "no value available: schema:name" ;
    ada:acceleratingVoltageDefault "90 kV" ;
    ada:tubeCurrentDefault "89 µA" ;
    ada:voxelSizeDefault "0.625 µm (A0180-A); 0.672 µm (A0180-B)" ;
    ada:xRayPreFilterDefault "Inbuilt LE4 filter (beam hardening reduction)" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorArraySize> a schema1:PropertyValue ;
    schema1:name "Detector Array Size" ;
    schema1:propertyID <https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorArraySize> ;
    schema1:value "2000 × 2000 pixels" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/opticalObjective> a schema1:PropertyValue ;
    schema1:name "Optical Objective" ;
    schema1:propertyID <https://ada.astromat.org/metadata/parameter/labxctTAPP/opticalObjective> ;
    schema1:value "4× objective lens" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayTubeAnodeMaterial> a schema1:PropertyValue ;
    schema1:name "X-ray Tube Anode Material" ;
    schema1:propertyID <https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayTubeAnodeMaterial> ;
    schema1:value "Tungsten" .


```


### labxctTAPP example Neuman2025
labxctTAPP instance derived from Neuman et al. 2025 / Shearer et al. 2024 (JGR / Space Sci. Rev.) Apollo 17 core 73002 Multi-volume stitching NSI custom, UTCT.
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
  "@id": "ex:labxctTAPP-Neuman2025",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "labxct protocol — Neuman2025",
  "schema:description": "labxctTAPP instance derived from Neuman et al. 2025 / Shearer et al. 2024 (JGR / Space Sci. Rev.) Apollo 17 core 73002 Multi-volume stitching NSI custom, UTCT (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:xRaySourceConfiguration = Feinfocus FXE 225.48 microfocal source; ada:detectorType = 2048 × 2048 Perkin Elmer flat panel (4096 × 4096 effective via Subpix); ada:beamHardeningCorrectionMethod = Software BHC applied during reconstruction.",
  "ada:targetMaterialTemplate": {
    "ada:defaultTargetMaterials": [
      "Lunar regolith"
    ],
    "ada:targetMaterialColumns": [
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
      }
    ]
  },
  "ada:targetFeature": "Voids, lithic clasts, stratigraphic layers in core",
  "schema:object": [
    {
      "schema:additionalType": [
        {
          "@id": "https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample"
        }
      ],
      "schema:additionalProperty": [
        {
          "@id": "ada:parameter/labxctTAPP/sampleDimensionsDefault",
          "@type": [
            "schema:PropertyValueSpecification"
          ],
          "schema:valueName": "sampleDimensionsDefault",
          "schema:name": "Sample Dimensions (L × W × H)",
          "ada:dataType": "string",
          "ada:fieldScope": "session",
          "schema:defaultValue": "~35 cm length core"
        }
      ],
      "@type": [
        "schema:Thing"
      ]
    }
  ],
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/labxctTAPP/sampleMountingMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "sampleMountingMethodDefault",
      "schema:name": "Sample Mounting Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Plexiglass tube (vertical); triple-sealed Teflon bag"
    },
    {
      "@id": "ada:parameter/labxctTAPP/detectorArraySize",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/detectorArraySize"
        }
      ],
      "schema:name": "Detector Array Size",
      "schema:value": "2048 × 2048 (physical); 4096 × 4096 (effective, NSI Subpix)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/rotationModeDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "rotationModeDefault",
      "schema:name": "Rotation Mode",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "N/A"
    },
    {
      "@id": "ada:parameter/labxctTAPP/ringArtifactCorrectionMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "ringArtifactCorrectionMethodDefault",
      "schema:name": "Ring Artifact Correction Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Post-reconstruction ring corrections applied"
    }
  ],
  "ada:xRaySourceConfiguration": "Feinfocus FXE 225.48 microfocal source",
  "ada:detectorType": "2048 × 2048 Perkin Elmer flat panel (4096 × 4096 effective via Subpix)",
  "schema:instrument": [
    {
      "schema:additionalType": [
        "XCT",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "ada:acceleratingVoltageDefault": "180 kV",
      "ada:tubeCurrentDefault": "0.18 mA (180 µA)",
      "ada:xRayPreFilterDefault": "0.72 mm Al",
      "schema:manufacturer": {
        "schema:name": "North Star Imaging",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Custom NSI instrument (North Star Imaging) at UTCT",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "ada:voxelSizeDefault": -9999,
      "@id": "ex:labxctTAPP-Neuman2025/instrument/XCT"
    }
  ],
  "ada:minimumSubVolumeOverlap": "~380 slices overlap between sub-volumes",
  "ada:beamHardeningCorrectionMethod": "Software BHC applied during reconstruction",
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:description": "Bulk specimen or fragment — drive tube scanned unopened: \"Prior to opening and processing, Apollo drive tubes 73001 and 73002 were transported to the UTCT Facility\" (Shearer et al. 2024, p.27); \"NASA curators removed the stainless-steel outer sleeve of 73002 and triple sealed the aluminum inner sleeve in teflon\" (Neuman et al. 2025, p.4)",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1
      },
      {
        "schema:name": "Data processing",
        "schema:additionalProperty": [
          {
            "@id": "ada:parameter/labxctTAPP/subVolumeStitchingAndRegistrationMethodDefault",
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:valueName": "subVolumeStitchingAndRegistrationMethodDefault",
            "schema:name": "Sub-volume Stitching and Registration Method",
            "ada:dataType": "string",
            "ada:fieldScope": "session",
            "schema:defaultValue": "Digital stitching (method not named); post-reconstruction ring and distortion corrections applied"
          }
        ],
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 2
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Lab-XCT analytical workflow"
  },
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:termCode": "Lab XCT",
      "schema:name": "Lab XCT"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "UTCT Facility, U. Texas"
  },
  "ada:samplingUnitType": "Whole sample (six overlapping cone-beam volumes stitched into one continuous dataset per core; the sub-volumes are an acquisition unit, not a reporting unit)",
  "ada:analyticalMode": [
    "Multi-volume stitching"
  ],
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
  "ada:applicableSampleDimensionRange": "no value available: ada:applicableSampleDimensionRange",
  "ada:outputDataFormatDefault": "missing",
  "ada:reconstructionAlgorithm": "missing",
  "ada:samplingUnitSelectionCriteriaDefault": "no value available: ada:samplingUnitSelectionCriteriaDefault",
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
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/XCT/tapp/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ada": "https://ada.astromat.org/metadata/",
      "ex": "https://example.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "prov": "http://www.w3.org/ns/prov#"
    }
  ],
  "@id": "ex:labxctTAPP-Neuman2025",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "labxct protocol \u2014 Neuman2025",
  "schema:description": "labxctTAPP instance derived from Neuman et al. 2025 / Shearer et al. 2024 (JGR / Space Sci. Rev.) Apollo 17 core 73002 Multi-volume stitching NSI custom, UTCT (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:xRaySourceConfiguration = Feinfocus FXE 225.48 microfocal source; ada:detectorType = 2048 \u00d7 2048 Perkin Elmer flat panel (4096 \u00d7 4096 effective via Subpix); ada:beamHardeningCorrectionMethod = Software BHC applied during reconstruction.",
  "ada:targetMaterialTemplate": {
    "ada:defaultTargetMaterials": [
      "Lunar regolith"
    ],
    "ada:targetMaterialColumns": [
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
      }
    ]
  },
  "ada:targetFeature": "Voids, lithic clasts, stratigraphic layers in core",
  "schema:object": [
    {
      "schema:additionalType": [
        {
          "@id": "https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample"
        }
      ],
      "schema:additionalProperty": [
        {
          "@id": "ada:parameter/labxctTAPP/sampleDimensionsDefault",
          "@type": [
            "schema:PropertyValueSpecification"
          ],
          "schema:valueName": "sampleDimensionsDefault",
          "schema:name": "Sample Dimensions (L \u00d7 W \u00d7 H)",
          "ada:dataType": "string",
          "ada:fieldScope": "session",
          "schema:defaultValue": "~35 cm length core"
        }
      ],
      "@type": [
        "schema:Thing"
      ]
    }
  ],
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/labxctTAPP/sampleMountingMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "sampleMountingMethodDefault",
      "schema:name": "Sample Mounting Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Plexiglass tube (vertical); triple-sealed Teflon bag"
    },
    {
      "@id": "ada:parameter/labxctTAPP/detectorArraySize",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/detectorArraySize"
        }
      ],
      "schema:name": "Detector Array Size",
      "schema:value": "2048 \u00d7 2048 (physical); 4096 \u00d7 4096 (effective, NSI Subpix)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/rotationModeDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "rotationModeDefault",
      "schema:name": "Rotation Mode",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "N/A"
    },
    {
      "@id": "ada:parameter/labxctTAPP/ringArtifactCorrectionMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "ringArtifactCorrectionMethodDefault",
      "schema:name": "Ring Artifact Correction Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Post-reconstruction ring corrections applied"
    }
  ],
  "ada:xRaySourceConfiguration": "Feinfocus FXE 225.48 microfocal source",
  "ada:detectorType": "2048 \u00d7 2048 Perkin Elmer flat panel (4096 \u00d7 4096 effective via Subpix)",
  "schema:instrument": [
    {
      "schema:additionalType": [
        "XCT",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "ada:acceleratingVoltageDefault": "180 kV",
      "ada:tubeCurrentDefault": "0.18 mA (180 \u00b5A)",
      "ada:xRayPreFilterDefault": "0.72 mm Al",
      "schema:manufacturer": {
        "schema:name": "North Star Imaging",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Custom NSI instrument (North Star Imaging) at UTCT",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "ada:voxelSizeDefault": -9999,
      "@id": "ex:labxctTAPP-Neuman2025/instrument/XCT"
    }
  ],
  "ada:minimumSubVolumeOverlap": "~380 slices overlap between sub-volumes",
  "ada:beamHardeningCorrectionMethod": "Software BHC applied during reconstruction",
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:description": "Bulk specimen or fragment \u2014 drive tube scanned unopened: \"Prior to opening and processing, Apollo drive tubes 73001 and 73002 were transported to the UTCT Facility\" (Shearer et al. 2024, p.27); \"NASA curators removed the stainless-steel outer sleeve of 73002 and triple sealed the aluminum inner sleeve in teflon\" (Neuman et al. 2025, p.4)",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1
      },
      {
        "schema:name": "Data processing",
        "schema:additionalProperty": [
          {
            "@id": "ada:parameter/labxctTAPP/subVolumeStitchingAndRegistrationMethodDefault",
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:valueName": "subVolumeStitchingAndRegistrationMethodDefault",
            "schema:name": "Sub-volume Stitching and Registration Method",
            "ada:dataType": "string",
            "ada:fieldScope": "session",
            "schema:defaultValue": "Digital stitching (method not named); post-reconstruction ring and distortion corrections applied"
          }
        ],
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 2
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Lab-XCT analytical workflow"
  },
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:termCode": "Lab XCT",
      "schema:name": "Lab XCT"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "UTCT Facility, U. Texas"
  },
  "ada:samplingUnitType": "Whole sample (six overlapping cone-beam volumes stitched into one continuous dataset per core; the sub-volumes are an acquisition unit, not a reporting unit)",
  "ada:analyticalMode": [
    "Multi-volume stitching"
  ],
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
  "ada:applicableSampleDimensionRange": "no value available: ada:applicableSampleDimensionRange",
  "ada:outputDataFormatDefault": "missing",
  "ada:reconstructionAlgorithm": "missing",
  "ada:samplingUnitSelectionCriteriaDefault": "no value available: ada:samplingUnitSelectionCriteriaDefault",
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

ex:labxctTAPP-Neuman2025 a schema1:Action,
        schema1:HowTo,
        prov:Plan,
        ada:TAPPDefinition,
        bios:LabProtocol ;
    schema1:actionProcess [ a schema1:HowTo ;
            schema1:name "Lab-XCT analytical workflow" ;
            schema1:step [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/labxctTAPP/subVolumeStitchingAndRegistrationMethodDefault> ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:name "Data processing" ;
                    schema1:position 2 ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "Bulk specimen or fragment — drive tube scanned unopened: \"Prior to opening and processing, Apollo drive tubes 73001 and 73002 were transported to the UTCT Facility\" (Shearer et al. 2024, p.27); \"NASA curators removed the stainless-steel outer sleeve of 73002 and triple sealed the aluminum inner sleeve in teflon\" (Neuman et al. 2025, p.4)" ;
                    schema1:name "Sample preparation" ;
                    schema1:position 1 ] ] ;
    schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorArraySize>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/ringArtifactCorrectionMethodDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/rotationModeDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleMountingMethodDefault> ;
    schema1:datePublished "no value available: schema:datePublished" ;
    schema1:description "labxctTAPP instance derived from Neuman et al. 2025 / Shearer et al. 2024 (JGR / Space Sci. Rev.) Apollo 17 core 73002 Multi-volume stitching NSI custom, UTCT (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:xRaySourceConfiguration = Feinfocus FXE 225.48 microfocal source; ada:detectorType = 2048 × 2048 Perkin Elmer flat panel (4096 × 4096 effective via Subpix); ada:beamHardeningCorrectionMethod = Software BHC applied during reconstruction." ;
    schema1:instrument <https://example.org/labxctTAPP-Neuman2025/instrument/XCT> ;
    schema1:location [ a schema1:Place ;
            schema1:name "UTCT Facility, U. Texas" ] ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:name "Lab XCT" ;
            schema1:termCode "Lab XCT" ] ;
    schema1:name "labxct protocol — Neuman2025" ;
    schema1:object [ a schema1:Thing ;
            schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleDimensionsDefault> ;
            schema1:additionalType <https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample> ] ;
    ada:analyticalMode "Multi-volume stitching" ;
    ada:applicableSampleDimensionRange "no value available: ada:applicableSampleDimensionRange" ;
    ada:beamHardeningCorrectionMethod "Software BHC applied during reconstruction" ;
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
    ada:detectorType "2048 × 2048 Perkin Elmer flat panel (4096 × 4096 effective via Subpix)" ;
    ada:minimumSubVolumeOverlap "~380 slices overlap between sub-volumes" ;
    ada:outputDataFormatDefault "missing" ;
    ada:reconstructionAlgorithm "missing" ;
    ada:samplingUnitSelectionCriteriaDefault "no value available: ada:samplingUnitSelectionCriteriaDefault" ;
    ada:samplingUnitType "Whole sample (six overlapping cone-beam volumes stitched into one continuous dataset per core; the sub-volumes are an acquisition unit, not a reporting unit)" ;
    ada:targetFeature "Voids, lithic clasts, stratigraphic layers in core" ;
    ada:targetMaterialTemplate [ ada:defaultTargetMaterials "Lunar regolith" ;
            ada:targetMaterialColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "targetMaterial" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ] ;
    ada:xRaySourceConfiguration "Feinfocus FXE 225.48 microfocal source" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/ringArtifactCorrectionMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Post-reconstruction ring corrections applied" ;
    schema1:name "Ring Artifact Correction Method" ;
    schema1:valueName "ringArtifactCorrectionMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/rotationModeDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "N/A" ;
    schema1:name "Rotation Mode" ;
    schema1:valueName "rotationModeDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleDimensionsDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "~35 cm length core" ;
    schema1:name "Sample Dimensions (L × W × H)" ;
    schema1:valueName "sampleDimensionsDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleMountingMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Plexiglass tube (vertical); triple-sealed Teflon bag" ;
    schema1:name "Sample Mounting Method" ;
    schema1:valueName "sampleMountingMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/subVolumeStitchingAndRegistrationMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Digital stitching (method not named); post-reconstruction ring and distortion corrections applied" ;
    schema1:name "Sub-volume Stitching and Registration Method" ;
    schema1:valueName "subVolumeStitchingAndRegistrationMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://example.org/labxctTAPP-Neuman2025/instrument/XCT> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "XCT" ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "North Star Imaging" ] ;
    schema1:model [ a schema1:ProductModel ;
            schema1:name "Custom NSI instrument (North Star Imaging) at UTCT" ] ;
    schema1:name "no value available: schema:name" ;
    ada:acceleratingVoltageDefault "180 kV" ;
    ada:tubeCurrentDefault "0.18 mA (180 µA)" ;
    ada:voxelSizeDefault -9999 ;
    ada:xRayPreFilterDefault "0.72 mm Al" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorArraySize> a schema1:PropertyValue ;
    schema1:name "Detector Array Size" ;
    schema1:propertyID <https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorArraySize> ;
    schema1:value "2048 × 2048 (physical); 4096 × 4096 (effective, NSI Subpix)" .


```


### labxctTAPP example Neuman2025-2
labxctTAPP instance derived from Neuman et al. 2025 (JGR Planets) Apollo 17 core 73001 Multi-volume stitching NSI custom, UTCT.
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
  "@id": "ex:labxctTAPP-Neuman2025-2",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "labxct protocol — Neuman2025-2",
  "schema:description": "labxctTAPP instance derived from Neuman et al. 2025 (JGR Planets) Apollo 17 core 73001 Multi-volume stitching NSI custom, UTCT (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:xRaySourceConfiguration = Feinfocus FXE 225.48 microfocal source; ada:detectorType = 2048 × 2048 Perkin Elmer flat panel (4096 × 4096 effective via Subpix); ada:beamHardeningCorrectionMethod = Software BHC (same factor as 73002 re-used).",
  "ada:targetMaterialTemplate": {
    "ada:defaultTargetMaterials": [
      "Lunar regolith"
    ],
    "ada:targetMaterialColumns": [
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
      }
    ]
  },
  "ada:targetFeature": "Voids, lithic clasts, stratigraphic layers in core (steel-sleeved)",
  "schema:object": [
    {
      "schema:additionalType": [
        {
          "@id": "https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample"
        }
      ],
      "schema:additionalProperty": [
        {
          "@id": "ada:parameter/labxctTAPP/sampleDimensionsDefault",
          "@type": [
            "schema:PropertyValueSpecification"
          ],
          "schema:valueName": "sampleDimensionsDefault",
          "schema:name": "Sample Dimensions (L × W × H)",
          "ada:dataType": "string",
          "ada:fieldScope": "session",
          "schema:defaultValue": "~35 cm length core"
        }
      ],
      "@type": [
        "schema:Thing"
      ]
    }
  ],
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/labxctTAPP/sampleMountingMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "sampleMountingMethodDefault",
      "schema:name": "Sample Mounting Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Custom PVC tube; core left in its stainless-steel outer sleeve — \"It was thus decided to leave the core in its stainless steel outer sleeve for scanning. The core was positioned for scanning in a custom PVC tube mount\" (Neuman et al. 2025, pp.4–5)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/detectorArraySize",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/detectorArraySize"
        }
      ],
      "schema:name": "Detector Array Size",
      "schema:value": "2048 × 2048 (physical); 4096 × 4096 (effective, NSI Subpix)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/rotationModeDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "rotationModeDefault",
      "schema:name": "Rotation Mode",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "N/A"
    },
    {
      "@id": "ada:parameter/labxctTAPP/ringArtifactCorrectionMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "ringArtifactCorrectionMethodDefault",
      "schema:name": "Ring Artifact Correction Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Post-reconstruction ring corrections applied"
    }
  ],
  "ada:xRaySourceConfiguration": "Feinfocus FXE 225.48 microfocal source",
  "ada:detectorType": "2048 × 2048 Perkin Elmer flat panel (4096 × 4096 effective via Subpix)",
  "schema:instrument": [
    {
      "schema:additionalType": [
        "XCT",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "ada:acceleratingVoltageDefault": "190 kV",
      "ada:xRayPreFilterDefault": "None (steel sleeve acts as effective filter)",
      "schema:manufacturer": {
        "schema:name": "North Star Imaging",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Custom NSI instrument (North Star Imaging) at UTCT",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "ada:tubeCurrentDefault": -9999,
      "ada:voxelSizeDefault": -9999,
      "@id": "ex:labxctTAPP-Neuman2025-2/instrument/XCT"
    }
  ],
  "ada:beamHardeningCorrectionMethod": "Software BHC (same factor as 73002 re-used)",
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:description": "Bulk specimen or fragment — drive tube scanned unopened; \"It was thus decided to leave the core in its stainless steel outer sleeve for scanning\" (pp.4–5)",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1
      },
      {
        "schema:name": "Data processing",
        "schema:additionalProperty": [
          {
            "@id": "ada:parameter/labxctTAPP/subVolumeStitchingAndRegistrationMethodDefault",
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:valueName": "subVolumeStitchingAndRegistrationMethodDefault",
            "schema:name": "Sub-volume Stitching and Registration Method",
            "ada:dataType": "string",
            "ada:fieldScope": "session",
            "schema:defaultValue": "Digital stitching; manual realignment of raw projection images for rotational misalignment (up to 0.35°); additional cone-beam, BH, and scattering corrections applied"
          }
        ],
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 2
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Lab-XCT analytical workflow"
  },
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:termCode": "Lab XCT",
      "schema:name": "Lab XCT"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "UTCT Facility, U. Texas"
  },
  "ada:samplingUnitType": "Whole sample (six overlapping cone-beam volumes stitched into one continuous dataset per core; the sub-volumes are an acquisition unit, not a reporting unit)",
  "ada:analyticalMode": [
    "Multi-volume stitching"
  ],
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
  "ada:applicableSampleDimensionRange": "no value available: ada:applicableSampleDimensionRange",
  "ada:minimumSubVolumeOverlap": -9999,
  "ada:outputDataFormatDefault": "missing",
  "ada:reconstructionAlgorithm": "missing",
  "ada:samplingUnitSelectionCriteriaDefault": "no value available: ada:samplingUnitSelectionCriteriaDefault",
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
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/XCT/tapp/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ada": "https://ada.astromat.org/metadata/",
      "ex": "https://example.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "prov": "http://www.w3.org/ns/prov#"
    }
  ],
  "@id": "ex:labxctTAPP-Neuman2025-2",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "labxct protocol \u2014 Neuman2025-2",
  "schema:description": "labxctTAPP instance derived from Neuman et al. 2025 (JGR Planets) Apollo 17 core 73001 Multi-volume stitching NSI custom, UTCT (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:xRaySourceConfiguration = Feinfocus FXE 225.48 microfocal source; ada:detectorType = 2048 \u00d7 2048 Perkin Elmer flat panel (4096 \u00d7 4096 effective via Subpix); ada:beamHardeningCorrectionMethod = Software BHC (same factor as 73002 re-used).",
  "ada:targetMaterialTemplate": {
    "ada:defaultTargetMaterials": [
      "Lunar regolith"
    ],
    "ada:targetMaterialColumns": [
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
      }
    ]
  },
  "ada:targetFeature": "Voids, lithic clasts, stratigraphic layers in core (steel-sleeved)",
  "schema:object": [
    {
      "schema:additionalType": [
        {
          "@id": "https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample"
        }
      ],
      "schema:additionalProperty": [
        {
          "@id": "ada:parameter/labxctTAPP/sampleDimensionsDefault",
          "@type": [
            "schema:PropertyValueSpecification"
          ],
          "schema:valueName": "sampleDimensionsDefault",
          "schema:name": "Sample Dimensions (L \u00d7 W \u00d7 H)",
          "ada:dataType": "string",
          "ada:fieldScope": "session",
          "schema:defaultValue": "~35 cm length core"
        }
      ],
      "@type": [
        "schema:Thing"
      ]
    }
  ],
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/labxctTAPP/sampleMountingMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "sampleMountingMethodDefault",
      "schema:name": "Sample Mounting Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Custom PVC tube; core left in its stainless-steel outer sleeve \u2014 \"It was thus decided to leave the core in its stainless steel outer sleeve for scanning. The core was positioned for scanning in a custom PVC tube mount\" (Neuman et al. 2025, pp.4\u20135)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/detectorArraySize",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/detectorArraySize"
        }
      ],
      "schema:name": "Detector Array Size",
      "schema:value": "2048 \u00d7 2048 (physical); 4096 \u00d7 4096 (effective, NSI Subpix)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/rotationModeDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "rotationModeDefault",
      "schema:name": "Rotation Mode",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "N/A"
    },
    {
      "@id": "ada:parameter/labxctTAPP/ringArtifactCorrectionMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "ringArtifactCorrectionMethodDefault",
      "schema:name": "Ring Artifact Correction Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Post-reconstruction ring corrections applied"
    }
  ],
  "ada:xRaySourceConfiguration": "Feinfocus FXE 225.48 microfocal source",
  "ada:detectorType": "2048 \u00d7 2048 Perkin Elmer flat panel (4096 \u00d7 4096 effective via Subpix)",
  "schema:instrument": [
    {
      "schema:additionalType": [
        "XCT",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "ada:acceleratingVoltageDefault": "190 kV",
      "ada:xRayPreFilterDefault": "None (steel sleeve acts as effective filter)",
      "schema:manufacturer": {
        "schema:name": "North Star Imaging",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Custom NSI instrument (North Star Imaging) at UTCT",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "ada:tubeCurrentDefault": -9999,
      "ada:voxelSizeDefault": -9999,
      "@id": "ex:labxctTAPP-Neuman2025-2/instrument/XCT"
    }
  ],
  "ada:beamHardeningCorrectionMethod": "Software BHC (same factor as 73002 re-used)",
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:description": "Bulk specimen or fragment \u2014 drive tube scanned unopened; \"It was thus decided to leave the core in its stainless steel outer sleeve for scanning\" (pp.4\u20135)",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1
      },
      {
        "schema:name": "Data processing",
        "schema:additionalProperty": [
          {
            "@id": "ada:parameter/labxctTAPP/subVolumeStitchingAndRegistrationMethodDefault",
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:valueName": "subVolumeStitchingAndRegistrationMethodDefault",
            "schema:name": "Sub-volume Stitching and Registration Method",
            "ada:dataType": "string",
            "ada:fieldScope": "session",
            "schema:defaultValue": "Digital stitching; manual realignment of raw projection images for rotational misalignment (up to 0.35\u00b0); additional cone-beam, BH, and scattering corrections applied"
          }
        ],
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 2
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Lab-XCT analytical workflow"
  },
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:termCode": "Lab XCT",
      "schema:name": "Lab XCT"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "UTCT Facility, U. Texas"
  },
  "ada:samplingUnitType": "Whole sample (six overlapping cone-beam volumes stitched into one continuous dataset per core; the sub-volumes are an acquisition unit, not a reporting unit)",
  "ada:analyticalMode": [
    "Multi-volume stitching"
  ],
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
  "ada:applicableSampleDimensionRange": "no value available: ada:applicableSampleDimensionRange",
  "ada:minimumSubVolumeOverlap": -9999,
  "ada:outputDataFormatDefault": "missing",
  "ada:reconstructionAlgorithm": "missing",
  "ada:samplingUnitSelectionCriteriaDefault": "no value available: ada:samplingUnitSelectionCriteriaDefault",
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

ex:labxctTAPP-Neuman2025-2 a schema1:Action,
        schema1:HowTo,
        prov:Plan,
        ada:TAPPDefinition,
        bios:LabProtocol ;
    schema1:actionProcess [ a schema1:HowTo ;
            schema1:name "Lab-XCT analytical workflow" ;
            schema1:step [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/labxctTAPP/subVolumeStitchingAndRegistrationMethodDefault> ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:name "Data processing" ;
                    schema1:position 2 ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "Bulk specimen or fragment — drive tube scanned unopened; \"It was thus decided to leave the core in its stainless steel outer sleeve for scanning\" (pp.4–5)" ;
                    schema1:name "Sample preparation" ;
                    schema1:position 1 ] ] ;
    schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorArraySize>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/ringArtifactCorrectionMethodDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/rotationModeDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleMountingMethodDefault> ;
    schema1:datePublished "no value available: schema:datePublished" ;
    schema1:description "labxctTAPP instance derived from Neuman et al. 2025 (JGR Planets) Apollo 17 core 73001 Multi-volume stitching NSI custom, UTCT (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:xRaySourceConfiguration = Feinfocus FXE 225.48 microfocal source; ada:detectorType = 2048 × 2048 Perkin Elmer flat panel (4096 × 4096 effective via Subpix); ada:beamHardeningCorrectionMethod = Software BHC (same factor as 73002 re-used)." ;
    schema1:instrument <https://example.org/labxctTAPP-Neuman2025-2/instrument/XCT> ;
    schema1:location [ a schema1:Place ;
            schema1:name "UTCT Facility, U. Texas" ] ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:name "Lab XCT" ;
            schema1:termCode "Lab XCT" ] ;
    schema1:name "labxct protocol — Neuman2025-2" ;
    schema1:object [ a schema1:Thing ;
            schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleDimensionsDefault> ;
            schema1:additionalType <https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample> ] ;
    ada:analyticalMode "Multi-volume stitching" ;
    ada:applicableSampleDimensionRange "no value available: ada:applicableSampleDimensionRange" ;
    ada:beamHardeningCorrectionMethod "Software BHC (same factor as 73002 re-used)" ;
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
    ada:detectorType "2048 × 2048 Perkin Elmer flat panel (4096 × 4096 effective via Subpix)" ;
    ada:minimumSubVolumeOverlap -9999 ;
    ada:outputDataFormatDefault "missing" ;
    ada:reconstructionAlgorithm "missing" ;
    ada:samplingUnitSelectionCriteriaDefault "no value available: ada:samplingUnitSelectionCriteriaDefault" ;
    ada:samplingUnitType "Whole sample (six overlapping cone-beam volumes stitched into one continuous dataset per core; the sub-volumes are an acquisition unit, not a reporting unit)" ;
    ada:targetFeature "Voids, lithic clasts, stratigraphic layers in core (steel-sleeved)" ;
    ada:targetMaterialTemplate [ ada:defaultTargetMaterials "Lunar regolith" ;
            ada:targetMaterialColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "targetMaterial" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ] ;
    ada:xRaySourceConfiguration "Feinfocus FXE 225.48 microfocal source" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/ringArtifactCorrectionMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Post-reconstruction ring corrections applied" ;
    schema1:name "Ring Artifact Correction Method" ;
    schema1:valueName "ringArtifactCorrectionMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/rotationModeDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "N/A" ;
    schema1:name "Rotation Mode" ;
    schema1:valueName "rotationModeDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleDimensionsDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "~35 cm length core" ;
    schema1:name "Sample Dimensions (L × W × H)" ;
    schema1:valueName "sampleDimensionsDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleMountingMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Custom PVC tube; core left in its stainless-steel outer sleeve — \"It was thus decided to leave the core in its stainless steel outer sleeve for scanning. The core was positioned for scanning in a custom PVC tube mount\" (Neuman et al. 2025, pp.4–5)" ;
    schema1:name "Sample Mounting Method" ;
    schema1:valueName "sampleMountingMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/subVolumeStitchingAndRegistrationMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Digital stitching; manual realignment of raw projection images for rotational misalignment (up to 0.35°); additional cone-beam, BH, and scattering corrections applied" ;
    schema1:name "Sub-volume Stitching and Registration Method" ;
    schema1:valueName "subVolumeStitchingAndRegistrationMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://example.org/labxctTAPP-Neuman2025-2/instrument/XCT> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "XCT" ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "North Star Imaging" ] ;
    schema1:model [ a schema1:ProductModel ;
            schema1:name "Custom NSI instrument (North Star Imaging) at UTCT" ] ;
    schema1:name "no value available: schema:name" ;
    ada:acceleratingVoltageDefault "190 kV" ;
    ada:tubeCurrentDefault -9999 ;
    ada:voxelSizeDefault -9999 ;
    ada:xRayPreFilterDefault "None (steel sleeve acts as effective filter)" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorArraySize> a schema1:PropertyValue ;
    schema1:name "Detector Array Size" ;
    schema1:propertyID <https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorArraySize> ;
    schema1:value "2048 × 2048 (physical); 4096 × 4096 (effective, NSI Subpix)" .


```


### labxctTAPP example Shearer2024
labxctTAPP instance derived from Shearer et al. 2024 (Space Sci. Rev.) Apollo 17 73001 CSVC Single-volume Nikon XTH 320 NASA JSC.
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
  "@id": "ex:labxctTAPP-Shearer2024",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "labxct protocol — Shearer2024",
  "schema:description": "labxctTAPP instance derived from Shearer et al. 2024 (Space Sci. Rev.) Apollo 17 73001 CSVC Single-volume Nikon XTH 320 NASA JSC (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:xRaySourceConfiguration = 225 kV multi-metal reflection target source.",
  "ada:targetMaterialTemplate": {
    "ada:defaultTargetMaterials": [
      "Lunar regolith"
    ],
    "ada:targetMaterialColumns": [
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
      }
    ]
  },
  "ada:targetFeature": "Internal structure of core vacuum seal container",
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/labxctTAPP/sampleMountingMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "sampleMountingMethodDefault",
      "schema:name": "Sample Mounting Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Sealed container (the unopened 73001 CSVC); stage holder N — \"Before piercing and gas extraction of the 73001 CSVC, an XCT scan of the bottom portion was collected\" (p.26); Fig. 7 shows the core \"still within the CSVC\" (p.27)"
    }
  ],
  "ada:xRaySourceConfiguration": "225 kV multi-metal reflection target source",
  "schema:instrument": [
    {
      "schema:additionalType": [
        "XCT",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "ada:acceleratingVoltageDefault": "215 kV",
      "ada:tubeCurrentDefault": "179 mA (possibly typo for µA per source)",
      "ada:voxelSizeDefault": "38.49 µm voxel edge",
      "schema:manufacturer": {
        "schema:name": "Nikon",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Nikon XTH 320",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "ada:xRayPreFilterDefault": "no value available: ada:xRayPreFilterDefault",
      "@id": "ex:labxctTAPP-Shearer2024/instrument/XCT"
    }
  ],
  "ada:reportedPropertyTemplate": {
    "ada:defaultReportedProperties": [
      "Space between the bottom tip of the CSVC and the Teflon cap",
      "Teflon cap location and integrity (nominal)"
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
      "schema:termCode": "Lab XCT",
      "schema:name": "Lab XCT"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "NASA JSC Astromaterials X-FaCT Lab"
  },
  "ada:samplingUnitType": "Whole sample (the 73001 CSVC container assembly)",
  "ada:analyticalMode": [
    "Single-volume"
  ],
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:description": "Bulk specimen or fragment — core scanned inside the unopened 73001 CSVC: \"Before piercing and gas extraction of the 73001 CSVC, an XCT scan of the bottom portion was collected\" (p.26); Fig. 7 shows the core \"still within the CSVC\" (p.27)",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 2
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Lab-XCT analytical workflow"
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
  "ada:applicableSampleDimensionRange": "no value available: ada:applicableSampleDimensionRange",
  "ada:beamHardeningCorrectionMethod": "missing",
  "ada:detectorType": "missing",
  "ada:minimumSubVolumeOverlap": -9999,
  "ada:outputDataFormatDefault": "missing",
  "ada:reconstructionAlgorithm": "missing",
  "ada:samplingUnitSelectionCriteriaDefault": "no value available: ada:samplingUnitSelectionCriteriaDefault",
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
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/XCT/tapp/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ada": "https://ada.astromat.org/metadata/",
      "ex": "https://example.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "prov": "http://www.w3.org/ns/prov#"
    }
  ],
  "@id": "ex:labxctTAPP-Shearer2024",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "labxct protocol \u2014 Shearer2024",
  "schema:description": "labxctTAPP instance derived from Shearer et al. 2024 (Space Sci. Rev.) Apollo 17 73001 CSVC Single-volume Nikon XTH 320 NASA JSC (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:xRaySourceConfiguration = 225 kV multi-metal reflection target source.",
  "ada:targetMaterialTemplate": {
    "ada:defaultTargetMaterials": [
      "Lunar regolith"
    ],
    "ada:targetMaterialColumns": [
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
      }
    ]
  },
  "ada:targetFeature": "Internal structure of core vacuum seal container",
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/labxctTAPP/sampleMountingMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "sampleMountingMethodDefault",
      "schema:name": "Sample Mounting Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Sealed container (the unopened 73001 CSVC); stage holder N \u2014 \"Before piercing and gas extraction of the 73001 CSVC, an XCT scan of the bottom portion was collected\" (p.26); Fig. 7 shows the core \"still within the CSVC\" (p.27)"
    }
  ],
  "ada:xRaySourceConfiguration": "225 kV multi-metal reflection target source",
  "schema:instrument": [
    {
      "schema:additionalType": [
        "XCT",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "ada:acceleratingVoltageDefault": "215 kV",
      "ada:tubeCurrentDefault": "179 mA (possibly typo for \u00b5A per source)",
      "ada:voxelSizeDefault": "38.49 \u00b5m voxel edge",
      "schema:manufacturer": {
        "schema:name": "Nikon",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Nikon XTH 320",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "ada:xRayPreFilterDefault": "no value available: ada:xRayPreFilterDefault",
      "@id": "ex:labxctTAPP-Shearer2024/instrument/XCT"
    }
  ],
  "ada:reportedPropertyTemplate": {
    "ada:defaultReportedProperties": [
      "Space between the bottom tip of the CSVC and the Teflon cap",
      "Teflon cap location and integrity (nominal)"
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
      "schema:termCode": "Lab XCT",
      "schema:name": "Lab XCT"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "NASA JSC Astromaterials X-FaCT Lab"
  },
  "ada:samplingUnitType": "Whole sample (the 73001 CSVC container assembly)",
  "ada:analyticalMode": [
    "Single-volume"
  ],
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:description": "Bulk specimen or fragment \u2014 core scanned inside the unopened 73001 CSVC: \"Before piercing and gas extraction of the 73001 CSVC, an XCT scan of the bottom portion was collected\" (p.26); Fig. 7 shows the core \"still within the CSVC\" (p.27)",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 2
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Lab-XCT analytical workflow"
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
  "ada:applicableSampleDimensionRange": "no value available: ada:applicableSampleDimensionRange",
  "ada:beamHardeningCorrectionMethod": "missing",
  "ada:detectorType": "missing",
  "ada:minimumSubVolumeOverlap": -9999,
  "ada:outputDataFormatDefault": "missing",
  "ada:reconstructionAlgorithm": "missing",
  "ada:samplingUnitSelectionCriteriaDefault": "no value available: ada:samplingUnitSelectionCriteriaDefault",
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

ex:labxctTAPP-Shearer2024 a schema1:Action,
        schema1:HowTo,
        prov:Plan,
        ada:TAPPDefinition,
        bios:LabProtocol ;
    schema1:actionProcess [ a schema1:HowTo ;
            schema1:name "Lab-XCT analytical workflow" ;
            schema1:step [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "Bulk specimen or fragment — core scanned inside the unopened 73001 CSVC: \"Before piercing and gas extraction of the 73001 CSVC, an XCT scan of the bottom portion was collected\" (p.26); Fig. 7 shows the core \"still within the CSVC\" (p.27)" ;
                    schema1:name "Sample preparation" ;
                    schema1:position 1 ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:name "Data processing" ;
                    schema1:position 2 ] ] ;
    schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleMountingMethodDefault> ;
    schema1:datePublished "no value available: schema:datePublished" ;
    schema1:description "labxctTAPP instance derived from Shearer et al. 2024 (Space Sci. Rev.) Apollo 17 73001 CSVC Single-volume Nikon XTH 320 NASA JSC (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:xRaySourceConfiguration = 225 kV multi-metal reflection target source." ;
    schema1:instrument <https://example.org/labxctTAPP-Shearer2024/instrument/XCT> ;
    schema1:location [ a schema1:Place ;
            schema1:name "NASA JSC Astromaterials X-FaCT Lab" ] ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:name "Lab XCT" ;
            schema1:termCode "Lab XCT" ] ;
    schema1:name "labxct protocol — Shearer2024" ;
    schema1:variableMeasured [ schema1:defaultValue "no value available: schema:defaultValue" ;
            schema1:name "Calibration Factor and Determination Method" ] ;
    ada:analyticalMode "Single-volume" ;
    ada:applicableSampleDimensionRange "no value available: ada:applicableSampleDimensionRange" ;
    ada:beamHardeningCorrectionMethod "missing" ;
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
    ada:detectorType "missing" ;
    ada:minimumSubVolumeOverlap -9999 ;
    ada:outputDataFormatDefault "missing" ;
    ada:reconstructionAlgorithm "missing" ;
    ada:reportedPropertyTemplate [ ada:defaultReportedProperties "Space between the bottom tip of the CSVC and the Teflon cap",
                "Teflon cap location and integrity (nominal)" ;
            ada:reportedPropertyColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "reportedProperty" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ] ;
    ada:samplingUnitSelectionCriteriaDefault "no value available: ada:samplingUnitSelectionCriteriaDefault" ;
    ada:samplingUnitType "Whole sample (the 73001 CSVC container assembly)" ;
    ada:targetFeature "Internal structure of core vacuum seal container" ;
    ada:targetMaterialTemplate [ ada:defaultTargetMaterials "Lunar regolith" ;
            ada:targetMaterialColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "targetMaterial" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ] ;
    ada:xRaySourceConfiguration "225 kV multi-metal reflection target source" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleMountingMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Sealed container (the unopened 73001 CSVC); stage holder N — \"Before piercing and gas extraction of the 73001 CSVC, an XCT scan of the bottom portion was collected\" (p.26); Fig. 7 shows the core \"still within the CSVC\" (p.27)" ;
    schema1:name "Sample Mounting Method" ;
    schema1:valueName "sampleMountingMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://example.org/labxctTAPP-Shearer2024/instrument/XCT> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "XCT" ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "Nikon" ] ;
    schema1:model [ a schema1:ProductModel ;
            schema1:name "Nikon XTH 320" ] ;
    schema1:name "no value available: schema:name" ;
    ada:acceleratingVoltageDefault "215 kV" ;
    ada:tubeCurrentDefault "179 mA (possibly typo for µA per source)" ;
    ada:voxelSizeDefault "38.49 µm voxel edge" ;
    ada:xRayPreFilterDefault "no value available: ada:xRayPreFilterDefault" .


```


### labxctTAPP example Shearer2024-2
labxctTAPP instance derived from Shearer et al. 2024 (Space Sci. Rev.) Apollo 17 particles Single-volume Nikon XTH 320 NASA JSC X-FaCT.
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
  "@id": "ex:labxctTAPP-Shearer2024-2",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "labxct protocol — Shearer2024-2",
  "schema:description": "labxctTAPP instance derived from Shearer et al. 2024 (Space Sci. Rev.) Apollo 17 particles Single-volume Nikon XTH 320 NASA JSC X-FaCT (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:xRaySourceConfiguration = 180 kV nano-focus transmission target source.",
  "ada:targetMaterialTemplate": {
    "ada:targetMaterialDeclaration": "Lunar regolith particles (Apollo 17 core)",
    "ada:targetMaterialColumns": [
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
      }
    ],
    "ada:defaultTargetMaterials": []
  },
  "ada:targetFeature": "Individual particle internal structure",
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/labxctTAPP/sampleMountingMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "sampleMountingMethodDefault",
      "schema:name": "Sample Mounting Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Triple-bagged in Teflon, wrapped in cylinder, placed in 1-cm plastic straw"
    },
    {
      "@id": "ada:parameter/labxctTAPP/xRayTubeAnodeMaterial",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/xRayTubeAnodeMaterial"
        }
      ],
      "schema:name": "X-ray Tube Anode Material",
      "schema:value": "Tungsten"
    },
    {
      "@id": "ada:parameter/labxctTAPP/xRayPowerDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "xRayPowerDefault",
      "schema:name": "X-ray Power",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 3.0,
      "schema:description": "3.0 W"
    }
  ],
  "ada:xRaySourceConfiguration": "180 kV nano-focus transmission target source",
  "schema:instrument": [
    {
      "schema:additionalType": [
        "XCT",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "ada:acceleratingVoltageDefault": "90 kV (typical; optimized per sample)",
      "ada:xRayPreFilterDefault": "0.1–0.25 mm Al (Bennu PE protocol range stated)",
      "ada:voxelSizeDefault": "2.8–20.6 µm (optimized per sample)",
      "schema:manufacturer": {
        "schema:name": "Nikon",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Nikon XTH 320",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "ada:tubeCurrentDefault": -9999,
      "@id": "ex:labxctTAPP-Shearer2024-2/instrument/XCT"
    }
  ],
  "ada:samplingUnitSelectionCriteriaDefault": "Particles >4 mm extracted during dissection are individually bagged and XCT scanned for classification and characterization, without destructive chipping, sectioning or dust removal",
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:termCode": "Lab XCT",
      "schema:name": "Lab XCT"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "NASA JSC Astromaterials X-FaCT Lab"
  },
  "ada:samplingUnitType": "Grain (individual extracted particles >4 mm, each individually bagged and scanned)",
  "ada:analyticalMode": [
    "Single-volume"
  ],
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:description": "Bulk specimen or fragment (as received) — extracted particles >4 mm \"are individually bagged and XCT scanned for classification and characterization without destructive chipping, sectioning, or dust removal\" (p.26)",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 2
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Lab-XCT analytical workflow"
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
  "ada:applicableSampleDimensionRange": "no value available: ada:applicableSampleDimensionRange",
  "ada:beamHardeningCorrectionMethod": "missing",
  "ada:detectorType": "missing",
  "ada:minimumSubVolumeOverlap": -9999,
  "ada:outputDataFormatDefault": "missing",
  "ada:reconstructionAlgorithm": "missing",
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
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/XCT/tapp/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ada": "https://ada.astromat.org/metadata/",
      "ex": "https://example.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "prov": "http://www.w3.org/ns/prov#"
    }
  ],
  "@id": "ex:labxctTAPP-Shearer2024-2",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "labxct protocol \u2014 Shearer2024-2",
  "schema:description": "labxctTAPP instance derived from Shearer et al. 2024 (Space Sci. Rev.) Apollo 17 particles Single-volume Nikon XTH 320 NASA JSC X-FaCT (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:xRaySourceConfiguration = 180 kV nano-focus transmission target source.",
  "ada:targetMaterialTemplate": {
    "ada:targetMaterialDeclaration": "Lunar regolith particles (Apollo 17 core)",
    "ada:targetMaterialColumns": [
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
      }
    ],
    "ada:defaultTargetMaterials": []
  },
  "ada:targetFeature": "Individual particle internal structure",
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/labxctTAPP/sampleMountingMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "sampleMountingMethodDefault",
      "schema:name": "Sample Mounting Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Triple-bagged in Teflon, wrapped in cylinder, placed in 1-cm plastic straw"
    },
    {
      "@id": "ada:parameter/labxctTAPP/xRayTubeAnodeMaterial",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/xRayTubeAnodeMaterial"
        }
      ],
      "schema:name": "X-ray Tube Anode Material",
      "schema:value": "Tungsten"
    },
    {
      "@id": "ada:parameter/labxctTAPP/xRayPowerDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "xRayPowerDefault",
      "schema:name": "X-ray Power",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 3.0,
      "schema:description": "3.0 W"
    }
  ],
  "ada:xRaySourceConfiguration": "180 kV nano-focus transmission target source",
  "schema:instrument": [
    {
      "schema:additionalType": [
        "XCT",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "ada:acceleratingVoltageDefault": "90 kV (typical; optimized per sample)",
      "ada:xRayPreFilterDefault": "0.1\u20130.25 mm Al (Bennu PE protocol range stated)",
      "ada:voxelSizeDefault": "2.8\u201320.6 \u00b5m (optimized per sample)",
      "schema:manufacturer": {
        "schema:name": "Nikon",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Nikon XTH 320",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "ada:tubeCurrentDefault": -9999,
      "@id": "ex:labxctTAPP-Shearer2024-2/instrument/XCT"
    }
  ],
  "ada:samplingUnitSelectionCriteriaDefault": "Particles >4 mm extracted during dissection are individually bagged and XCT scanned for classification and characterization, without destructive chipping, sectioning or dust removal",
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:termCode": "Lab XCT",
      "schema:name": "Lab XCT"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "NASA JSC Astromaterials X-FaCT Lab"
  },
  "ada:samplingUnitType": "Grain (individual extracted particles >4 mm, each individually bagged and scanned)",
  "ada:analyticalMode": [
    "Single-volume"
  ],
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:description": "Bulk specimen or fragment (as received) \u2014 extracted particles >4 mm \"are individually bagged and XCT scanned for classification and characterization without destructive chipping, sectioning, or dust removal\" (p.26)",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 2
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Lab-XCT analytical workflow"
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
  "ada:applicableSampleDimensionRange": "no value available: ada:applicableSampleDimensionRange",
  "ada:beamHardeningCorrectionMethod": "missing",
  "ada:detectorType": "missing",
  "ada:minimumSubVolumeOverlap": -9999,
  "ada:outputDataFormatDefault": "missing",
  "ada:reconstructionAlgorithm": "missing",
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

ex:labxctTAPP-Shearer2024-2 a schema1:Action,
        schema1:HowTo,
        prov:Plan,
        ada:TAPPDefinition,
        bios:LabProtocol ;
    schema1:actionProcess [ a schema1:HowTo ;
            schema1:name "Lab-XCT analytical workflow" ;
            schema1:step [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "Bulk specimen or fragment (as received) — extracted particles >4 mm \"are individually bagged and XCT scanned for classification and characterization without destructive chipping, sectioning, or dust removal\" (p.26)" ;
                    schema1:name "Sample preparation" ;
                    schema1:position 1 ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:name "Data processing" ;
                    schema1:position 2 ] ] ;
    schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleMountingMethodDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayPowerDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayTubeAnodeMaterial> ;
    schema1:datePublished "no value available: schema:datePublished" ;
    schema1:description "labxctTAPP instance derived from Shearer et al. 2024 (Space Sci. Rev.) Apollo 17 particles Single-volume Nikon XTH 320 NASA JSC X-FaCT (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:xRaySourceConfiguration = 180 kV nano-focus transmission target source." ;
    schema1:instrument <https://example.org/labxctTAPP-Shearer2024-2/instrument/XCT> ;
    schema1:location [ a schema1:Place ;
            schema1:name "NASA JSC Astromaterials X-FaCT Lab" ] ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:name "Lab XCT" ;
            schema1:termCode "Lab XCT" ] ;
    schema1:name "labxct protocol — Shearer2024-2" ;
    ada:analyticalMode "Single-volume" ;
    ada:applicableSampleDimensionRange "no value available: ada:applicableSampleDimensionRange" ;
    ada:beamHardeningCorrectionMethod "missing" ;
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
    ada:detectorType "missing" ;
    ada:minimumSubVolumeOverlap -9999 ;
    ada:outputDataFormatDefault "missing" ;
    ada:reconstructionAlgorithm "missing" ;
    ada:samplingUnitSelectionCriteriaDefault "Particles >4 mm extracted during dissection are individually bagged and XCT scanned for classification and characterization, without destructive chipping, sectioning or dust removal" ;
    ada:samplingUnitType "Grain (individual extracted particles >4 mm, each individually bagged and scanned)" ;
    ada:targetFeature "Individual particle internal structure" ;
    ada:targetMaterialTemplate [ ada:targetMaterialColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "targetMaterial" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ;
            ada:targetMaterialDeclaration "Lunar regolith particles (Apollo 17 core)" ] ;
    ada:xRaySourceConfiguration "180 kV nano-focus transmission target source" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleMountingMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Triple-bagged in Teflon, wrapped in cylinder, placed in 1-cm plastic straw" ;
    schema1:name "Sample Mounting Method" ;
    schema1:valueName "sampleMountingMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayPowerDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 3e+00 ;
    schema1:description "3.0 W" ;
    schema1:name "X-ray Power" ;
    schema1:valueName "xRayPowerDefault" ;
    ada:dataType "number" ;
    ada:fieldScope "session" .

<https://example.org/labxctTAPP-Shearer2024-2/instrument/XCT> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "XCT" ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "Nikon" ] ;
    schema1:model [ a schema1:ProductModel ;
            schema1:name "Nikon XTH 320" ] ;
    schema1:name "no value available: schema:name" ;
    ada:acceleratingVoltageDefault "90 kV (typical; optimized per sample)" ;
    ada:tubeCurrentDefault -9999 ;
    ada:voxelSizeDefault "2.8–20.6 µm (optimized per sample)" ;
    ada:xRayPreFilterDefault "0.1–0.25 mm Al (Bennu PE protocol range stated)" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayTubeAnodeMaterial> a schema1:PropertyValue ;
    schema1:name "X-ray Tube Anode Material" ;
    schema1:propertyID <https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayTubeAnodeMaterial> ;
    schema1:value "Tungsten" .


```


### labxctTAPP example Tomkinson2015
labxctTAPP instance derived from Tomkinson et al. 2015 (MAPS) NWA 5790 nakhlite Single-volume Nikon Metris XTH 225 U. Manchester.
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
  "@id": "ex:labxctTAPP-Tomkinson2015",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "labxct protocol — Tomkinson2015",
  "schema:description": "labxctTAPP instance derived from Tomkinson et al. 2015 (MAPS) NWA 5790 nakhlite Single-volume Nikon Metris XTH 225 U. Manchester (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:reconstructionAlgorithm = Filtered back projection (Nikon proprietary).",
  "ada:targetMaterialTemplate": {
    "ada:defaultTargetMaterials": [
      "Martian meteorite"
    ],
    "ada:targetMaterialColumns": [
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
      }
    ]
  },
  "ada:targetFeature": "Modal mineralogy (vol%); secondary minerals",
  "schema:object": [
    {
      "schema:additionalType": [
        {
          "@id": "https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample"
        }
      ],
      "schema:additionalProperty": [
        {
          "@id": "ada:parameter/labxctTAPP/sampleDimensionsDefault",
          "@type": [
            "schema:PropertyValueSpecification"
          ],
          "schema:valueName": "sampleDimensionsDefault",
          "schema:name": "Sample Dimensions (L × W × H)",
          "ada:dataType": "string",
          "ada:fieldScope": "session",
          "schema:defaultValue": "~1.1 × 1.2 × 0.8 cm"
        }
      ],
      "@type": [
        "schema:Thing"
      ]
    }
  ],
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/labxctTAPP/xRayTubeAnodeMaterial",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/xRayTubeAnodeMaterial"
        }
      ],
      "schema:name": "X-ray Tube Anode Material",
      "schema:value": "Copper"
    },
    {
      "@id": "ada:parameter/labxctTAPP/numberOfProjectionsDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "numberOfProjectionsDefault",
      "schema:name": "Number of Projections",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 3143
    },
    {
      "@id": "ada:parameter/labxctTAPP/exposureTimePerProjectionDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "exposureTimePerProjectionDefault",
      "schema:name": "Exposure Time per Projection",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 20,
      "schema:description": "20 s"
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationMethodDefault",
      "schema:name": "Segmentation Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Manual segmentation of 2D slices; grayscale threshold applied to 3D volume"
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationThresholdValuesOrCriteriaDefault",
      "schema:name": "Segmentation Threshold Values or Criteria",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Thresholds not given numerically; SEM images used to define phases; errors from threshold + subvoxel variability generally <5% for grains >125 voxels"
    },
    {
      "@id": "ada:parameter/labxctTAPP/phaseIdentificationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "phaseIdentificationMethodDefault",
      "schema:name": "Phase Identification Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Phases: augite, mesostasis, olivine, titanomagnetite, pore space — identified by grayscale correlated to linear attenuation coefficients; verified with SEM"
    },
    {
      "@id": "ada:parameter/labxctTAPP/partialVolumeEffectCriteriaDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "partialVolumeEffectCriteriaDefault",
      "schema:name": "Partial Volume Effect Criteria",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Errors from threshold + PVE generally <5% for grains >125 voxels; features smaller than ~3 voxels unreliable"
    }
  ],
  "schema:instrument": [
    {
      "ada:toolRole": "dataReduction",
      "schema:name": "Avizo™",
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    },
    {
      "schema:additionalType": [
        "XCT",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "ada:acceleratingVoltageDefault": "120 keV (reported in paper as 'accelerating voltage of 120 keV'; likely typo for 120 kV)",
      "ada:voxelSizeDefault": "10.3 × 10.3 × 10.3 µm³",
      "schema:manufacturer": {
        "schema:name": "Nikon",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Nikon Metris XTH 225",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "ada:tubeCurrentDefault": -9999,
      "ada:xRayPreFilterDefault": "no value available: ada:xRayPreFilterDefault",
      "@id": "ex:labxctTAPP-Tomkinson2015/instrument/XCT"
    }
  ],
  "ada:samplingUnitSelectionCriteriaDefault": "Single 2.7 g chip (~1.1 x 1.2 x 0.8 cm) taken from the outer part of one stone, selected because it provides a profile from the weathered exterior to the fresh interior; six 2-D slices at ~1 mm spacing extracted for modal analysis",
  "ada:reconstructionAlgorithm": "Filtered back projection (Nikon proprietary)",
  "ada:reportedPropertyTemplate": {
    "ada:defaultReportedProperties": [
      "Modal mineralogy (vol%) for augite, mesostasis, olivine and titanomagnetite",
      "slice area (mm2)"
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
      "schema:termCode": "Lab XCT",
      "schema:name": "Lab XCT"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "Manchester X-ray Imaging Facility, U. Manchester"
  },
  "schema:relatedLink": [
    {
      "schema:linkRelationship": "coupledTechnique",
      "schema:target": {
        "schema:name": "SEM-BSE (qualitative comparison)",
        "schema:description": "BSE images compared with XCT attenuation contrast"
      },
      "@type": [
        "schema:CreativeWork"
      ],
      "schema:url": "http://www.opengis.net/def/nil/OGC/0/missing"
    }
  ],
  "ada:samplingUnitType": "Sub-volume (modal mineralogy reported for six 2-D XCT slices at ~1 mm spacing and for the entire chip volume)",
  "ada:analyticalMode": [
    "Single-volume"
  ],
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:description": "Bulk specimen or fragment — \"a single 2.7 g chip\" (p.3), characterised \"Prior to destructive sampling\" (p.3); \"The entire 2.7 g chip was scanned by XCT\" (p.6)",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 2
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Lab-XCT analytical workflow"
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
  "ada:applicableSampleDimensionRange": "no value available: ada:applicableSampleDimensionRange",
  "ada:beamHardeningCorrectionMethod": "missing",
  "ada:detectorType": "missing",
  "ada:minimumSubVolumeOverlap": -9999,
  "ada:outputDataFormatDefault": "missing",
  "ada:xRaySourceConfiguration": "missing",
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
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/XCT/tapp/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ada": "https://ada.astromat.org/metadata/",
      "ex": "https://example.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "prov": "http://www.w3.org/ns/prov#"
    }
  ],
  "@id": "ex:labxctTAPP-Tomkinson2015",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "labxct protocol \u2014 Tomkinson2015",
  "schema:description": "labxctTAPP instance derived from Tomkinson et al. 2015 (MAPS) NWA 5790 nakhlite Single-volume Nikon Metris XTH 225 U. Manchester (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:reconstructionAlgorithm = Filtered back projection (Nikon proprietary).",
  "ada:targetMaterialTemplate": {
    "ada:defaultTargetMaterials": [
      "Martian meteorite"
    ],
    "ada:targetMaterialColumns": [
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
      }
    ]
  },
  "ada:targetFeature": "Modal mineralogy (vol%); secondary minerals",
  "schema:object": [
    {
      "schema:additionalType": [
        {
          "@id": "https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample"
        }
      ],
      "schema:additionalProperty": [
        {
          "@id": "ada:parameter/labxctTAPP/sampleDimensionsDefault",
          "@type": [
            "schema:PropertyValueSpecification"
          ],
          "schema:valueName": "sampleDimensionsDefault",
          "schema:name": "Sample Dimensions (L \u00d7 W \u00d7 H)",
          "ada:dataType": "string",
          "ada:fieldScope": "session",
          "schema:defaultValue": "~1.1 \u00d7 1.2 \u00d7 0.8 cm"
        }
      ],
      "@type": [
        "schema:Thing"
      ]
    }
  ],
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/labxctTAPP/xRayTubeAnodeMaterial",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/xRayTubeAnodeMaterial"
        }
      ],
      "schema:name": "X-ray Tube Anode Material",
      "schema:value": "Copper"
    },
    {
      "@id": "ada:parameter/labxctTAPP/numberOfProjectionsDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "numberOfProjectionsDefault",
      "schema:name": "Number of Projections",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 3143
    },
    {
      "@id": "ada:parameter/labxctTAPP/exposureTimePerProjectionDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "exposureTimePerProjectionDefault",
      "schema:name": "Exposure Time per Projection",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 20,
      "schema:description": "20 s"
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationMethodDefault",
      "schema:name": "Segmentation Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Manual segmentation of 2D slices; grayscale threshold applied to 3D volume"
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationThresholdValuesOrCriteriaDefault",
      "schema:name": "Segmentation Threshold Values or Criteria",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Thresholds not given numerically; SEM images used to define phases; errors from threshold + subvoxel variability generally <5% for grains >125 voxels"
    },
    {
      "@id": "ada:parameter/labxctTAPP/phaseIdentificationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "phaseIdentificationMethodDefault",
      "schema:name": "Phase Identification Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Phases: augite, mesostasis, olivine, titanomagnetite, pore space \u2014 identified by grayscale correlated to linear attenuation coefficients; verified with SEM"
    },
    {
      "@id": "ada:parameter/labxctTAPP/partialVolumeEffectCriteriaDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "partialVolumeEffectCriteriaDefault",
      "schema:name": "Partial Volume Effect Criteria",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Errors from threshold + PVE generally <5% for grains >125 voxels; features smaller than ~3 voxels unreliable"
    }
  ],
  "schema:instrument": [
    {
      "ada:toolRole": "dataReduction",
      "schema:name": "Avizo\u2122",
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    },
    {
      "schema:additionalType": [
        "XCT",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "ada:acceleratingVoltageDefault": "120 keV (reported in paper as 'accelerating voltage of 120 keV'; likely typo for 120 kV)",
      "ada:voxelSizeDefault": "10.3 \u00d7 10.3 \u00d7 10.3 \u00b5m\u00b3",
      "schema:manufacturer": {
        "schema:name": "Nikon",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Nikon Metris XTH 225",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "ada:tubeCurrentDefault": -9999,
      "ada:xRayPreFilterDefault": "no value available: ada:xRayPreFilterDefault",
      "@id": "ex:labxctTAPP-Tomkinson2015/instrument/XCT"
    }
  ],
  "ada:samplingUnitSelectionCriteriaDefault": "Single 2.7 g chip (~1.1 x 1.2 x 0.8 cm) taken from the outer part of one stone, selected because it provides a profile from the weathered exterior to the fresh interior; six 2-D slices at ~1 mm spacing extracted for modal analysis",
  "ada:reconstructionAlgorithm": "Filtered back projection (Nikon proprietary)",
  "ada:reportedPropertyTemplate": {
    "ada:defaultReportedProperties": [
      "Modal mineralogy (vol%) for augite, mesostasis, olivine and titanomagnetite",
      "slice area (mm2)"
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
      "schema:termCode": "Lab XCT",
      "schema:name": "Lab XCT"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "Manchester X-ray Imaging Facility, U. Manchester"
  },
  "schema:relatedLink": [
    {
      "schema:linkRelationship": "coupledTechnique",
      "schema:target": {
        "schema:name": "SEM-BSE (qualitative comparison)",
        "schema:description": "BSE images compared with XCT attenuation contrast"
      },
      "@type": [
        "schema:CreativeWork"
      ],
      "schema:url": "http://www.opengis.net/def/nil/OGC/0/missing"
    }
  ],
  "ada:samplingUnitType": "Sub-volume (modal mineralogy reported for six 2-D XCT slices at ~1 mm spacing and for the entire chip volume)",
  "ada:analyticalMode": [
    "Single-volume"
  ],
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:description": "Bulk specimen or fragment \u2014 \"a single 2.7 g chip\" (p.3), characterised \"Prior to destructive sampling\" (p.3); \"The entire 2.7 g chip was scanned by XCT\" (p.6)",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 2
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Lab-XCT analytical workflow"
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
  "ada:applicableSampleDimensionRange": "no value available: ada:applicableSampleDimensionRange",
  "ada:beamHardeningCorrectionMethod": "missing",
  "ada:detectorType": "missing",
  "ada:minimumSubVolumeOverlap": -9999,
  "ada:outputDataFormatDefault": "missing",
  "ada:xRaySourceConfiguration": "missing",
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

ex:labxctTAPP-Tomkinson2015 a schema1:Action,
        schema1:HowTo,
        prov:Plan,
        ada:TAPPDefinition,
        bios:LabProtocol ;
    schema1:actionProcess [ a schema1:HowTo ;
            schema1:name "Lab-XCT analytical workflow" ;
            schema1:step [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "Bulk specimen or fragment — \"a single 2.7 g chip\" (p.3), characterised \"Prior to destructive sampling\" (p.3); \"The entire 2.7 g chip was scanned by XCT\" (p.6)" ;
                    schema1:name "Sample preparation" ;
                    schema1:position 1 ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:name "Data processing" ;
                    schema1:position 2 ] ] ;
    schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/labxctTAPP/exposureTimePerProjectionDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/numberOfProjectionsDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/partialVolumeEffectCriteriaDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/phaseIdentificationMethodDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationMethodDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayTubeAnodeMaterial> ;
    schema1:datePublished "no value available: schema:datePublished" ;
    schema1:description "labxctTAPP instance derived from Tomkinson et al. 2015 (MAPS) NWA 5790 nakhlite Single-volume Nikon Metris XTH 225 U. Manchester (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:reconstructionAlgorithm = Filtered back projection (Nikon proprietary)." ;
    schema1:instrument [ a schema1:SoftwareApplication ;
            schema1:additionalType <https://www.wikidata.org/entity/Q7397> ;
            schema1:name "Avizo™" ;
            ada:toolRole "dataReduction" ],
        <https://example.org/labxctTAPP-Tomkinson2015/instrument/XCT> ;
    schema1:location [ a schema1:Place ;
            schema1:name "Manchester X-ray Imaging Facility, U. Manchester" ] ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:name "Lab XCT" ;
            schema1:termCode "Lab XCT" ] ;
    schema1:name "labxct protocol — Tomkinson2015" ;
    schema1:object [ a schema1:Thing ;
            schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleDimensionsDefault> ;
            schema1:additionalType <https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample> ] ;
    schema1:relatedLink [ a schema1:CreativeWork ;
            schema1:linkRelationship "coupledTechnique" ;
            schema1:target [ schema1:description "BSE images compared with XCT attenuation contrast" ;
                    schema1:name "SEM-BSE (qualitative comparison)" ] ;
            schema1:url "http://www.opengis.net/def/nil/OGC/0/missing" ] ;
    schema1:variableMeasured [ schema1:defaultValue "no value available: schema:defaultValue" ;
            schema1:name "Calibration Factor and Determination Method" ] ;
    ada:analyticalMode "Single-volume" ;
    ada:applicableSampleDimensionRange "no value available: ada:applicableSampleDimensionRange" ;
    ada:beamHardeningCorrectionMethod "missing" ;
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
    ada:detectorType "missing" ;
    ada:minimumSubVolumeOverlap -9999 ;
    ada:outputDataFormatDefault "missing" ;
    ada:reconstructionAlgorithm "Filtered back projection (Nikon proprietary)" ;
    ada:reportedPropertyTemplate [ ada:defaultReportedProperties "Modal mineralogy (vol%) for augite, mesostasis, olivine and titanomagnetite",
                "slice area (mm2)" ;
            ada:reportedPropertyColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "reportedProperty" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ] ;
    ada:samplingUnitSelectionCriteriaDefault "Single 2.7 g chip (~1.1 x 1.2 x 0.8 cm) taken from the outer part of one stone, selected because it provides a profile from the weathered exterior to the fresh interior; six 2-D slices at ~1 mm spacing extracted for modal analysis" ;
    ada:samplingUnitType "Sub-volume (modal mineralogy reported for six 2-D XCT slices at ~1 mm spacing and for the entire chip volume)" ;
    ada:targetFeature "Modal mineralogy (vol%); secondary minerals" ;
    ada:targetMaterialTemplate [ ada:defaultTargetMaterials "Martian meteorite" ;
            ada:targetMaterialColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "targetMaterial" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ] ;
    ada:xRaySourceConfiguration "missing" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/exposureTimePerProjectionDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 20 ;
    schema1:description "20 s" ;
    schema1:name "Exposure Time per Projection" ;
    schema1:valueName "exposureTimePerProjectionDefault" ;
    ada:dataType "number" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/numberOfProjectionsDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 3143 ;
    schema1:name "Number of Projections" ;
    schema1:valueName "numberOfProjectionsDefault" ;
    ada:dataType "integer" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/partialVolumeEffectCriteriaDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Errors from threshold + PVE generally <5% for grains >125 voxels; features smaller than ~3 voxels unreliable" ;
    schema1:name "Partial Volume Effect Criteria" ;
    schema1:valueName "partialVolumeEffectCriteriaDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/phaseIdentificationMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Phases: augite, mesostasis, olivine, titanomagnetite, pore space — identified by grayscale correlated to linear attenuation coefficients; verified with SEM" ;
    schema1:name "Phase Identification Method" ;
    schema1:valueName "phaseIdentificationMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleDimensionsDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "~1.1 × 1.2 × 0.8 cm" ;
    schema1:name "Sample Dimensions (L × W × H)" ;
    schema1:valueName "sampleDimensionsDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Manual segmentation of 2D slices; grayscale threshold applied to 3D volume" ;
    schema1:name "Segmentation Method" ;
    schema1:valueName "segmentationMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Thresholds not given numerically; SEM images used to define phases; errors from threshold + subvoxel variability generally <5% for grains >125 voxels" ;
    schema1:name "Segmentation Threshold Values or Criteria" ;
    schema1:valueName "segmentationThresholdValuesOrCriteriaDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://example.org/labxctTAPP-Tomkinson2015/instrument/XCT> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "XCT" ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "Nikon" ] ;
    schema1:model [ a schema1:ProductModel ;
            schema1:name "Nikon Metris XTH 225" ] ;
    schema1:name "no value available: schema:name" ;
    ada:acceleratingVoltageDefault "120 keV (reported in paper as 'accelerating voltage of 120 keV'; likely typo for 120 kV)" ;
    ada:tubeCurrentDefault -9999 ;
    ada:voxelSizeDefault "10.3 × 10.3 × 10.3 µm³" ;
    ada:xRayPreFilterDefault "no value available: ada:xRayPreFilterDefault" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayTubeAnodeMaterial> a schema1:PropertyValue ;
    schema1:name "X-ray Tube Anode Material" ;
    schema1:propertyID <https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayTubeAnodeMaterial> ;
    schema1:value "Copper" .


```


### labxctTAPP example Glavin2023
labxctTAPP instance derived from Glavin et al. 2023 (MAPS) Murchison CM2 Single-volume Nikon XTH 320 NASA JSC X-FaCT.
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
  "@id": "ex:labxctTAPP-Glavin2023",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "labxct protocol — Glavin2023",
  "schema:description": "labxctTAPP instance derived from Glavin et al. 2023 (MAPS) Murchison CM2 Single-volume Nikon XTH 320 NASA JSC X-FaCT (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:xRaySourceConfiguration = 180 kV nano-focus tungsten transmission source (~1 µm spot size); ada:detectorType = 2000 × 2000 pixel Perkin Elmer flat panel CCD; ada:reconstructionAlgorithm = Filtered back projection (FBP); ada:beamHardeningCorrectionMethod = None (intentionally unfiltered; no software BHC mentioned); ada:outputDataFormatDefault = TIFF (continuous series of 2D TIFF images).",
  "ada:targetMaterialTemplate": {
    "ada:targetMaterialDeclaration": "CM2 carbonaceous chondrite (Murchison)",
    "ada:targetMaterialColumns": [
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
      }
    ],
    "ada:defaultTargetMaterials": []
  },
  "ada:targetFeature": "Radiation dose assessment (not mineralogy)",
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/labxctTAPP/sampleMountingMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "sampleMountingMethodDefault",
      "schema:name": "Sample Mounting Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Glass vial placed in scanner"
    },
    {
      "@id": "ada:parameter/labxctTAPP/xRayTubeAnodeMaterial",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/xRayTubeAnodeMaterial"
        }
      ],
      "schema:name": "X-ray Tube Anode Material",
      "schema:value": "Tungsten"
    },
    {
      "@id": "ada:parameter/labxctTAPP/detectorArraySize",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/detectorArraySize"
        }
      ],
      "schema:name": "Detector Array Size",
      "schema:value": "2000 × 2000 pixels"
    },
    {
      "@id": "ada:parameter/labxctTAPP/sourceToObjectDistanceDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "sourceToObjectDistanceDefault",
      "schema:name": "Source-to-Object Distance (SOD)",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 39.22,
      "schema:description": "39.22 mm"
    },
    {
      "@id": "ada:parameter/labxctTAPP/sourceToDetectorDistanceDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "sourceToDetectorDistanceDefault",
      "schema:name": "Source-to-Detector Distance (SDD)",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 679.51,
      "schema:description": "679.51 mm"
    },
    {
      "@id": "ada:parameter/labxctTAPP/rotationRangeDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "rotationRangeDefault",
      "schema:name": "Rotation Range",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 360,
      "schema:description": "360° (continuous)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/numberOfProjectionsDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "numberOfProjectionsDefault",
      "schema:name": "Number of Projections",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 3141
    },
    {
      "@id": "ada:parameter/labxctTAPP/rotationStepSizeDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "rotationStepSizeDefault",
      "schema:name": "Rotation Step Size",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 0.115,
      "schema:description": "0.115°"
    },
    {
      "@id": "ada:parameter/labxctTAPP/exposureTimePerProjectionDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "exposureTimePerProjectionDefault",
      "schema:name": "Exposure Time per Projection",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 1.0,
      "schema:description": "1.00 s per frame"
    },
    {
      "@id": "ada:parameter/labxctTAPP/framesAveragedPerProjectionDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "framesAveragedPerProjectionDefault",
      "schema:name": "Frames Averaged per Projection",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 8,
      "schema:description": "8 frames averaged per projection"
    },
    {
      "@id": "ada:parameter/labxctTAPP/rotationModeDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "rotationModeDefault",
      "schema:name": "Rotation Mode",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "N/A"
    }
  ],
  "ada:xRaySourceConfiguration": "180 kV nano-focus tungsten transmission source (~1 µm spot size)",
  "ada:detectorType": "2000 × 2000 pixel Perkin Elmer flat panel CCD",
  "schema:instrument": [
    {
      "ada:toolRole": "dataReduction",
      "schema:name": "Nikon CTAgentPro v5.4 (FBP algorithm)",
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    },
    {
      "schema:additionalType": [
        "XCT",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "ada:acceleratingVoltageDefault": "160 keV (paper reports as X-ray photon energy; equivalent to 160 kV tube voltage)",
      "ada:tubeCurrentDefault": "38 µA",
      "ada:xRayPreFilterDefault": "None (intentionally unfiltered; worst-case dose experiment)",
      "ada:voxelSizeDefault": "11.54 µm (cubic voxel edge)",
      "schema:manufacturer": {
        "schema:name": "Nikon",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Nikon XTH 320",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "@id": "ex:labxctTAPP-Glavin2023/instrument/XCT"
    }
  ],
  "ada:reconstructionAlgorithm": "Filtered back projection (FBP)",
  "ada:beamHardeningCorrectionMethod": "None (intentionally unfiltered; no software BHC mentioned)",
  "ada:outputDataFormatDefault": "TIFF (continuous series of 2D TIFF images)",
  "ada:reportedPropertyTemplate": {
    "ada:defaultReportedProperties": [
      "Absorbed x-ray dose (~180 Gy, the maximum a Bennu sample would receive during an XCT imaging experiment)"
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
      "schema:termCode": "Lab XCT",
      "schema:name": "Lab XCT"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "NASA JSC Astromaterials X-FaCT Lab"
  },
  "ada:samplingUnitType": "Aliquot (~1 g crushed Murchison B in a glass vial)",
  "ada:analyticalMode": [
    "Single-volume"
  ],
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:description": "Powder or crushed split — chips \"lightly crushed by hand\", then \"further ground down by hand with a pestle until no visible fragments could be observed\", vortex mixed 3 min and \"split into two approximately equal mass portions\" (p.3); Murchison B (4.6430 g) was scanned",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 2
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Lab-XCT analytical workflow"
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
  "ada:applicableSampleDimensionRange": "no value available: ada:applicableSampleDimensionRange",
  "ada:minimumSubVolumeOverlap": -9999,
  "ada:samplingUnitSelectionCriteriaDefault": "no value available: ada:samplingUnitSelectionCriteriaDefault",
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
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/XCT/tapp/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ada": "https://ada.astromat.org/metadata/",
      "ex": "https://example.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "prov": "http://www.w3.org/ns/prov#"
    }
  ],
  "@id": "ex:labxctTAPP-Glavin2023",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "labxct protocol \u2014 Glavin2023",
  "schema:description": "labxctTAPP instance derived from Glavin et al. 2023 (MAPS) Murchison CM2 Single-volume Nikon XTH 320 NASA JSC X-FaCT (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:xRaySourceConfiguration = 180 kV nano-focus tungsten transmission source (~1 \u00b5m spot size); ada:detectorType = 2000 \u00d7 2000 pixel Perkin Elmer flat panel CCD; ada:reconstructionAlgorithm = Filtered back projection (FBP); ada:beamHardeningCorrectionMethod = None (intentionally unfiltered; no software BHC mentioned); ada:outputDataFormatDefault = TIFF (continuous series of 2D TIFF images).",
  "ada:targetMaterialTemplate": {
    "ada:targetMaterialDeclaration": "CM2 carbonaceous chondrite (Murchison)",
    "ada:targetMaterialColumns": [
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
      }
    ],
    "ada:defaultTargetMaterials": []
  },
  "ada:targetFeature": "Radiation dose assessment (not mineralogy)",
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/labxctTAPP/sampleMountingMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "sampleMountingMethodDefault",
      "schema:name": "Sample Mounting Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Glass vial placed in scanner"
    },
    {
      "@id": "ada:parameter/labxctTAPP/xRayTubeAnodeMaterial",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/xRayTubeAnodeMaterial"
        }
      ],
      "schema:name": "X-ray Tube Anode Material",
      "schema:value": "Tungsten"
    },
    {
      "@id": "ada:parameter/labxctTAPP/detectorArraySize",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/detectorArraySize"
        }
      ],
      "schema:name": "Detector Array Size",
      "schema:value": "2000 \u00d7 2000 pixels"
    },
    {
      "@id": "ada:parameter/labxctTAPP/sourceToObjectDistanceDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "sourceToObjectDistanceDefault",
      "schema:name": "Source-to-Object Distance (SOD)",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 39.22,
      "schema:description": "39.22 mm"
    },
    {
      "@id": "ada:parameter/labxctTAPP/sourceToDetectorDistanceDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "sourceToDetectorDistanceDefault",
      "schema:name": "Source-to-Detector Distance (SDD)",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 679.51,
      "schema:description": "679.51 mm"
    },
    {
      "@id": "ada:parameter/labxctTAPP/rotationRangeDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "rotationRangeDefault",
      "schema:name": "Rotation Range",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 360,
      "schema:description": "360\u00b0 (continuous)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/numberOfProjectionsDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "numberOfProjectionsDefault",
      "schema:name": "Number of Projections",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 3141
    },
    {
      "@id": "ada:parameter/labxctTAPP/rotationStepSizeDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "rotationStepSizeDefault",
      "schema:name": "Rotation Step Size",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 0.115,
      "schema:description": "0.115\u00b0"
    },
    {
      "@id": "ada:parameter/labxctTAPP/exposureTimePerProjectionDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "exposureTimePerProjectionDefault",
      "schema:name": "Exposure Time per Projection",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 1.0,
      "schema:description": "1.00 s per frame"
    },
    {
      "@id": "ada:parameter/labxctTAPP/framesAveragedPerProjectionDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "framesAveragedPerProjectionDefault",
      "schema:name": "Frames Averaged per Projection",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 8,
      "schema:description": "8 frames averaged per projection"
    },
    {
      "@id": "ada:parameter/labxctTAPP/rotationModeDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "rotationModeDefault",
      "schema:name": "Rotation Mode",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "N/A"
    }
  ],
  "ada:xRaySourceConfiguration": "180 kV nano-focus tungsten transmission source (~1 \u00b5m spot size)",
  "ada:detectorType": "2000 \u00d7 2000 pixel Perkin Elmer flat panel CCD",
  "schema:instrument": [
    {
      "ada:toolRole": "dataReduction",
      "schema:name": "Nikon CTAgentPro v5.4 (FBP algorithm)",
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    },
    {
      "schema:additionalType": [
        "XCT",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "ada:acceleratingVoltageDefault": "160 keV (paper reports as X-ray photon energy; equivalent to 160 kV tube voltage)",
      "ada:tubeCurrentDefault": "38 \u00b5A",
      "ada:xRayPreFilterDefault": "None (intentionally unfiltered; worst-case dose experiment)",
      "ada:voxelSizeDefault": "11.54 \u00b5m (cubic voxel edge)",
      "schema:manufacturer": {
        "schema:name": "Nikon",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Nikon XTH 320",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "@id": "ex:labxctTAPP-Glavin2023/instrument/XCT"
    }
  ],
  "ada:reconstructionAlgorithm": "Filtered back projection (FBP)",
  "ada:beamHardeningCorrectionMethod": "None (intentionally unfiltered; no software BHC mentioned)",
  "ada:outputDataFormatDefault": "TIFF (continuous series of 2D TIFF images)",
  "ada:reportedPropertyTemplate": {
    "ada:defaultReportedProperties": [
      "Absorbed x-ray dose (~180 Gy, the maximum a Bennu sample would receive during an XCT imaging experiment)"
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
      "schema:termCode": "Lab XCT",
      "schema:name": "Lab XCT"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "NASA JSC Astromaterials X-FaCT Lab"
  },
  "ada:samplingUnitType": "Aliquot (~1 g crushed Murchison B in a glass vial)",
  "ada:analyticalMode": [
    "Single-volume"
  ],
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:description": "Powder or crushed split \u2014 chips \"lightly crushed by hand\", then \"further ground down by hand with a pestle until no visible fragments could be observed\", vortex mixed 3 min and \"split into two approximately equal mass portions\" (p.3); Murchison B (4.6430 g) was scanned",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 2
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Lab-XCT analytical workflow"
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
  "ada:applicableSampleDimensionRange": "no value available: ada:applicableSampleDimensionRange",
  "ada:minimumSubVolumeOverlap": -9999,
  "ada:samplingUnitSelectionCriteriaDefault": "no value available: ada:samplingUnitSelectionCriteriaDefault",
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

ex:labxctTAPP-Glavin2023 a schema1:Action,
        schema1:HowTo,
        prov:Plan,
        ada:TAPPDefinition,
        bios:LabProtocol ;
    schema1:actionProcess [ a schema1:HowTo ;
            schema1:name "Lab-XCT analytical workflow" ;
            schema1:step [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "Powder or crushed split — chips \"lightly crushed by hand\", then \"further ground down by hand with a pestle until no visible fragments could be observed\", vortex mixed 3 min and \"split into two approximately equal mass portions\" (p.3); Murchison B (4.6430 g) was scanned" ;
                    schema1:name "Sample preparation" ;
                    schema1:position 1 ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:name "Data processing" ;
                    schema1:position 2 ] ] ;
    schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorArraySize>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/exposureTimePerProjectionDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/framesAveragedPerProjectionDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/numberOfProjectionsDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/rotationModeDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/rotationRangeDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/rotationStepSizeDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleMountingMethodDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/sourceToDetectorDistanceDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/sourceToObjectDistanceDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayTubeAnodeMaterial> ;
    schema1:datePublished "no value available: schema:datePublished" ;
    schema1:description "labxctTAPP instance derived from Glavin et al. 2023 (MAPS) Murchison CM2 Single-volume Nikon XTH 320 NASA JSC X-FaCT (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:xRaySourceConfiguration = 180 kV nano-focus tungsten transmission source (~1 µm spot size); ada:detectorType = 2000 × 2000 pixel Perkin Elmer flat panel CCD; ada:reconstructionAlgorithm = Filtered back projection (FBP); ada:beamHardeningCorrectionMethod = None (intentionally unfiltered; no software BHC mentioned); ada:outputDataFormatDefault = TIFF (continuous series of 2D TIFF images)." ;
    schema1:instrument [ a schema1:SoftwareApplication ;
            schema1:additionalType <https://www.wikidata.org/entity/Q7397> ;
            schema1:name "Nikon CTAgentPro v5.4 (FBP algorithm)" ;
            ada:toolRole "dataReduction" ],
        <https://example.org/labxctTAPP-Glavin2023/instrument/XCT> ;
    schema1:location [ a schema1:Place ;
            schema1:name "NASA JSC Astromaterials X-FaCT Lab" ] ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:name "Lab XCT" ;
            schema1:termCode "Lab XCT" ] ;
    schema1:name "labxct protocol — Glavin2023" ;
    schema1:variableMeasured [ schema1:defaultValue "no value available: schema:defaultValue" ;
            schema1:name "Calibration Factor and Determination Method" ] ;
    ada:analyticalMode "Single-volume" ;
    ada:applicableSampleDimensionRange "no value available: ada:applicableSampleDimensionRange" ;
    ada:beamHardeningCorrectionMethod "None (intentionally unfiltered; no software BHC mentioned)" ;
    ada:calibrationAssignmentTemplate [ ada:calibrationAssignmentColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "targetSpecies" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ],
                [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "targetMaterial" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ] ;
    ada:detectorType "2000 × 2000 pixel Perkin Elmer flat panel CCD" ;
    ada:minimumSubVolumeOverlap -9999 ;
    ada:outputDataFormatDefault "TIFF (continuous series of 2D TIFF images)" ;
    ada:reconstructionAlgorithm "Filtered back projection (FBP)" ;
    ada:reportedPropertyTemplate [ ada:defaultReportedProperties "Absorbed x-ray dose (~180 Gy, the maximum a Bennu sample would receive during an XCT imaging experiment)" ;
            ada:reportedPropertyColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "reportedProperty" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ] ;
    ada:samplingUnitSelectionCriteriaDefault "no value available: ada:samplingUnitSelectionCriteriaDefault" ;
    ada:samplingUnitType "Aliquot (~1 g crushed Murchison B in a glass vial)" ;
    ada:targetFeature "Radiation dose assessment (not mineralogy)" ;
    ada:targetMaterialTemplate [ ada:targetMaterialColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "targetMaterial" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ;
            ada:targetMaterialDeclaration "CM2 carbonaceous chondrite (Murchison)" ] ;
    ada:xRaySourceConfiguration "180 kV nano-focus tungsten transmission source (~1 µm spot size)" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/exposureTimePerProjectionDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 1e+00 ;
    schema1:description "1.00 s per frame" ;
    schema1:name "Exposure Time per Projection" ;
    schema1:valueName "exposureTimePerProjectionDefault" ;
    ada:dataType "number" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/framesAveragedPerProjectionDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 8 ;
    schema1:description "8 frames averaged per projection" ;
    schema1:name "Frames Averaged per Projection" ;
    schema1:valueName "framesAveragedPerProjectionDefault" ;
    ada:dataType "integer" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/numberOfProjectionsDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 3141 ;
    schema1:name "Number of Projections" ;
    schema1:valueName "numberOfProjectionsDefault" ;
    ada:dataType "integer" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/rotationModeDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "N/A" ;
    schema1:name "Rotation Mode" ;
    schema1:valueName "rotationModeDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/rotationRangeDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 360 ;
    schema1:description "360° (continuous)" ;
    schema1:name "Rotation Range" ;
    schema1:valueName "rotationRangeDefault" ;
    ada:dataType "number" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/rotationStepSizeDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 1.15e-01 ;
    schema1:description "0.115°" ;
    schema1:name "Rotation Step Size" ;
    schema1:valueName "rotationStepSizeDefault" ;
    ada:dataType "number" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleMountingMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Glass vial placed in scanner" ;
    schema1:name "Sample Mounting Method" ;
    schema1:valueName "sampleMountingMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/sourceToDetectorDistanceDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 6.7951e+02 ;
    schema1:description "679.51 mm" ;
    schema1:name "Source-to-Detector Distance (SDD)" ;
    schema1:valueName "sourceToDetectorDistanceDefault" ;
    ada:dataType "number" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/sourceToObjectDistanceDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 3.922e+01 ;
    schema1:description "39.22 mm" ;
    schema1:name "Source-to-Object Distance (SOD)" ;
    schema1:valueName "sourceToObjectDistanceDefault" ;
    ada:dataType "number" ;
    ada:fieldScope "session" .

<https://example.org/labxctTAPP-Glavin2023/instrument/XCT> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "XCT" ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "Nikon" ] ;
    schema1:model [ a schema1:ProductModel ;
            schema1:name "Nikon XTH 320" ] ;
    schema1:name "no value available: schema:name" ;
    ada:acceleratingVoltageDefault "160 keV (paper reports as X-ray photon energy; equivalent to 160 kV tube voltage)" ;
    ada:tubeCurrentDefault "38 µA" ;
    ada:voxelSizeDefault "11.54 µm (cubic voxel edge)" ;
    ada:xRayPreFilterDefault "None (intentionally unfiltered; worst-case dose experiment)" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorArraySize> a schema1:PropertyValue ;
    schema1:name "Detector Array Size" ;
    schema1:propertyID <https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorArraySize> ;
    schema1:value "2000 × 2000 pixels" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayTubeAnodeMaterial> a schema1:PropertyValue ;
    schema1:name "X-ray Tube Anode Material" ;
    schema1:propertyID <https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayTubeAnodeMaterial> ;
    schema1:value "Tungsten" .


```


### labxctTAPP example Dias2019
labxctTAPP instance derived from Nascimento-Dias et al. 2019 (Appl. Radiat. Isot.) NWA 8277 + NWA 6963 Single-volume Bruker Skyscan 1173.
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
  "@id": "ex:labxctTAPP-Dias2019",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "labxct protocol — Dias2019",
  "schema:description": "labxctTAPP instance derived from Nascimento-Dias et al. 2019 (Appl. Radiat. Isot.) NWA 8277 + NWA 6963 Single-volume Bruker Skyscan 1173 (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:detectorType = Flat panel detector (2240 × 2240 pixels); ada:beamHardeningCorrectionMethod = Hardware filter (1.0 mm Al); software BHC in NRecon not mentioned.",
  "ada:targetMaterialTemplate": {
    "ada:defaultTargetMaterials": [
      "Lunar meteorite",
      "Martian meteorite"
    ],
    "ada:targetMaterialColumns": [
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
      }
    ]
  },
  "ada:targetFeature": "Internal structure; porosity; density contrast",
  "schema:object": [
    {
      "schema:additionalType": [
        {
          "@id": "https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample"
        }
      ],
      "schema:additionalProperty": [
        {
          "@id": "ada:parameter/labxctTAPP/sampleDimensionsDefault",
          "@type": [
            "schema:PropertyValueSpecification"
          ],
          "schema:valueName": "sampleDimensionsDefault",
          "schema:name": "Sample Dimensions (L × W × H)",
          "ada:dataType": "string",
          "ada:fieldScope": "session",
          "schema:defaultValue": "~4 mm fragments"
        }
      ],
      "@type": [
        "schema:Thing"
      ]
    }
  ],
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/labxctTAPP/sampleMountingMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "sampleMountingMethodDefault",
      "schema:name": "Sample Mounting Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Polystyrene support"
    },
    {
      "@id": "ada:parameter/labxctTAPP/detectorArraySize",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/detectorArraySize"
        }
      ],
      "schema:name": "Detector Array Size",
      "schema:value": "2240 × 2240 pixels"
    },
    {
      "@id": "ada:parameter/labxctTAPP/rotationRangeDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "rotationRangeDefault",
      "schema:name": "Rotation Range",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 360,
      "schema:description": "360°"
    },
    {
      "@id": "ada:parameter/labxctTAPP/rotationStepSizeDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "rotationStepSizeDefault",
      "schema:name": "Rotation Step Size",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 0.4,
      "schema:description": "0.4°/step"
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationMethodDefault",
      "schema:name": "Segmentation Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Adaptive (mean) thresholding"
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationThresholdValuesOrCriteriaDefault",
      "schema:name": "Segmentation Threshold Values or Criteria",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Adaptive mean threshold; total analyzed VOI for NWA 8277 = 5.39 mm³"
    },
    {
      "@id": "ada:parameter/labxctTAPP/phaseIdentificationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "phaseIdentificationMethodDefault",
      "schema:name": "Phase Identification Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Three density regions: high, medium, low density; porosity separate"
    }
  ],
  "ada:detectorType": "Flat panel detector (2240 × 2240 pixels)",
  "schema:instrument": [
    {
      "ada:toolRole": "dataReduction",
      "schema:name": "DataViewer; CTVox; CTAn (Bruker proprietary suite)",
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    },
    {
      "schema:additionalType": [
        "XCT",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "ada:acceleratingVoltageDefault": "50 kV",
      "ada:tubeCurrentDefault": "160 µA",
      "ada:xRayPreFilterDefault": "1.0 mm aluminum",
      "ada:voxelSizeDefault": "5.34 µm",
      "schema:manufacturer": {
        "schema:name": "Bruker",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Bruker/Skyscan 1173",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "@id": "ex:labxctTAPP-Dias2019/instrument/XCT"
    }
  ],
  "ada:beamHardeningCorrectionMethod": "Hardware filter (1.0 mm Al); software BHC in NRecon not mentioned",
  "ada:reportedPropertyTemplate": {
    "ada:defaultReportedProperties": [
      "Density and porosity",
      "proportions, volume, size, shape and spatial distribution of internal structure"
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
      "schema:termCode": "Lab XCT",
      "schema:name": "Lab XCT"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "Nuclear Instrumentation Lab, COPPE, UFRJ, Brazil"
  },
  "schema:relatedLink": [
    {
      "schema:linkRelationship": "coupledTechnique",
      "schema:target": {
        "schema:name": "Micro-XRF (same samples)",
        "schema:description": "Micro-XRF performed on same meteorite fragments after XCT"
      },
      "@type": [
        "schema:CreativeWork"
      ],
      "schema:url": "http://www.opengis.net/def/nil/OGC/0/missing"
    }
  ],
  "ada:samplingUnitType": "Whole sample (one scan per meteorite specimen: NWA 8277, NWA 6963)",
  "ada:analyticalMode": [
    "Single-volume"
  ],
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:description": "Bulk specimen or fragment — \"fragments of about 4 mm of both meteorites were analyzed through X-ray micro-CT\" (p.5)",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 2
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Lab-XCT analytical workflow"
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
  "ada:applicableSampleDimensionRange": "no value available: ada:applicableSampleDimensionRange",
  "ada:minimumSubVolumeOverlap": -9999,
  "ada:outputDataFormatDefault": "missing",
  "ada:reconstructionAlgorithm": "missing",
  "ada:samplingUnitSelectionCriteriaDefault": "no value available: ada:samplingUnitSelectionCriteriaDefault",
  "ada:xRaySourceConfiguration": "missing",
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
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/XCT/tapp/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ada": "https://ada.astromat.org/metadata/",
      "ex": "https://example.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "prov": "http://www.w3.org/ns/prov#"
    }
  ],
  "@id": "ex:labxctTAPP-Dias2019",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "labxct protocol \u2014 Dias2019",
  "schema:description": "labxctTAPP instance derived from Nascimento-Dias et al. 2019 (Appl. Radiat. Isot.) NWA 8277 + NWA 6963 Single-volume Bruker Skyscan 1173 (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:detectorType = Flat panel detector (2240 \u00d7 2240 pixels); ada:beamHardeningCorrectionMethod = Hardware filter (1.0 mm Al); software BHC in NRecon not mentioned.",
  "ada:targetMaterialTemplate": {
    "ada:defaultTargetMaterials": [
      "Lunar meteorite",
      "Martian meteorite"
    ],
    "ada:targetMaterialColumns": [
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
      }
    ]
  },
  "ada:targetFeature": "Internal structure; porosity; density contrast",
  "schema:object": [
    {
      "schema:additionalType": [
        {
          "@id": "https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample"
        }
      ],
      "schema:additionalProperty": [
        {
          "@id": "ada:parameter/labxctTAPP/sampleDimensionsDefault",
          "@type": [
            "schema:PropertyValueSpecification"
          ],
          "schema:valueName": "sampleDimensionsDefault",
          "schema:name": "Sample Dimensions (L \u00d7 W \u00d7 H)",
          "ada:dataType": "string",
          "ada:fieldScope": "session",
          "schema:defaultValue": "~4 mm fragments"
        }
      ],
      "@type": [
        "schema:Thing"
      ]
    }
  ],
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/labxctTAPP/sampleMountingMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "sampleMountingMethodDefault",
      "schema:name": "Sample Mounting Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Polystyrene support"
    },
    {
      "@id": "ada:parameter/labxctTAPP/detectorArraySize",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/detectorArraySize"
        }
      ],
      "schema:name": "Detector Array Size",
      "schema:value": "2240 \u00d7 2240 pixels"
    },
    {
      "@id": "ada:parameter/labxctTAPP/rotationRangeDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "rotationRangeDefault",
      "schema:name": "Rotation Range",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 360,
      "schema:description": "360\u00b0"
    },
    {
      "@id": "ada:parameter/labxctTAPP/rotationStepSizeDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "rotationStepSizeDefault",
      "schema:name": "Rotation Step Size",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 0.4,
      "schema:description": "0.4\u00b0/step"
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationMethodDefault",
      "schema:name": "Segmentation Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Adaptive (mean) thresholding"
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationThresholdValuesOrCriteriaDefault",
      "schema:name": "Segmentation Threshold Values or Criteria",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Adaptive mean threshold; total analyzed VOI for NWA 8277 = 5.39 mm\u00b3"
    },
    {
      "@id": "ada:parameter/labxctTAPP/phaseIdentificationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "phaseIdentificationMethodDefault",
      "schema:name": "Phase Identification Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Three density regions: high, medium, low density; porosity separate"
    }
  ],
  "ada:detectorType": "Flat panel detector (2240 \u00d7 2240 pixels)",
  "schema:instrument": [
    {
      "ada:toolRole": "dataReduction",
      "schema:name": "DataViewer; CTVox; CTAn (Bruker proprietary suite)",
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    },
    {
      "schema:additionalType": [
        "XCT",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "ada:acceleratingVoltageDefault": "50 kV",
      "ada:tubeCurrentDefault": "160 \u00b5A",
      "ada:xRayPreFilterDefault": "1.0 mm aluminum",
      "ada:voxelSizeDefault": "5.34 \u00b5m",
      "schema:manufacturer": {
        "schema:name": "Bruker",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Bruker/Skyscan 1173",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "@id": "ex:labxctTAPP-Dias2019/instrument/XCT"
    }
  ],
  "ada:beamHardeningCorrectionMethod": "Hardware filter (1.0 mm Al); software BHC in NRecon not mentioned",
  "ada:reportedPropertyTemplate": {
    "ada:defaultReportedProperties": [
      "Density and porosity",
      "proportions, volume, size, shape and spatial distribution of internal structure"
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
      "schema:termCode": "Lab XCT",
      "schema:name": "Lab XCT"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "Nuclear Instrumentation Lab, COPPE, UFRJ, Brazil"
  },
  "schema:relatedLink": [
    {
      "schema:linkRelationship": "coupledTechnique",
      "schema:target": {
        "schema:name": "Micro-XRF (same samples)",
        "schema:description": "Micro-XRF performed on same meteorite fragments after XCT"
      },
      "@type": [
        "schema:CreativeWork"
      ],
      "schema:url": "http://www.opengis.net/def/nil/OGC/0/missing"
    }
  ],
  "ada:samplingUnitType": "Whole sample (one scan per meteorite specimen: NWA 8277, NWA 6963)",
  "ada:analyticalMode": [
    "Single-volume"
  ],
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:description": "Bulk specimen or fragment \u2014 \"fragments of about 4 mm of both meteorites were analyzed through X-ray micro-CT\" (p.5)",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 2
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Lab-XCT analytical workflow"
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
  "ada:applicableSampleDimensionRange": "no value available: ada:applicableSampleDimensionRange",
  "ada:minimumSubVolumeOverlap": -9999,
  "ada:outputDataFormatDefault": "missing",
  "ada:reconstructionAlgorithm": "missing",
  "ada:samplingUnitSelectionCriteriaDefault": "no value available: ada:samplingUnitSelectionCriteriaDefault",
  "ada:xRaySourceConfiguration": "missing",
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

ex:labxctTAPP-Dias2019 a schema1:Action,
        schema1:HowTo,
        prov:Plan,
        ada:TAPPDefinition,
        bios:LabProtocol ;
    schema1:actionProcess [ a schema1:HowTo ;
            schema1:name "Lab-XCT analytical workflow" ;
            schema1:step [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "Bulk specimen or fragment — \"fragments of about 4 mm of both meteorites were analyzed through X-ray micro-CT\" (p.5)" ;
                    schema1:name "Sample preparation" ;
                    schema1:position 1 ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:name "Data processing" ;
                    schema1:position 2 ] ] ;
    schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorArraySize>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/phaseIdentificationMethodDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/rotationRangeDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/rotationStepSizeDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleMountingMethodDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationMethodDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault> ;
    schema1:datePublished "no value available: schema:datePublished" ;
    schema1:description "labxctTAPP instance derived from Nascimento-Dias et al. 2019 (Appl. Radiat. Isot.) NWA 8277 + NWA 6963 Single-volume Bruker Skyscan 1173 (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:detectorType = Flat panel detector (2240 × 2240 pixels); ada:beamHardeningCorrectionMethod = Hardware filter (1.0 mm Al); software BHC in NRecon not mentioned." ;
    schema1:instrument [ a schema1:SoftwareApplication ;
            schema1:additionalType <https://www.wikidata.org/entity/Q7397> ;
            schema1:name "DataViewer; CTVox; CTAn (Bruker proprietary suite)" ;
            ada:toolRole "dataReduction" ],
        <https://example.org/labxctTAPP-Dias2019/instrument/XCT> ;
    schema1:location [ a schema1:Place ;
            schema1:name "Nuclear Instrumentation Lab, COPPE, UFRJ, Brazil" ] ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:name "Lab XCT" ;
            schema1:termCode "Lab XCT" ] ;
    schema1:name "labxct protocol — Dias2019" ;
    schema1:object [ a schema1:Thing ;
            schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleDimensionsDefault> ;
            schema1:additionalType <https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample> ] ;
    schema1:relatedLink [ a schema1:CreativeWork ;
            schema1:linkRelationship "coupledTechnique" ;
            schema1:target [ schema1:description "Micro-XRF performed on same meteorite fragments after XCT" ;
                    schema1:name "Micro-XRF (same samples)" ] ;
            schema1:url "http://www.opengis.net/def/nil/OGC/0/missing" ] ;
    schema1:variableMeasured [ schema1:defaultValue "no value available: schema:defaultValue" ;
            schema1:name "Calibration Factor and Determination Method" ] ;
    ada:analyticalMode "Single-volume" ;
    ada:applicableSampleDimensionRange "no value available: ada:applicableSampleDimensionRange" ;
    ada:beamHardeningCorrectionMethod "Hardware filter (1.0 mm Al); software BHC in NRecon not mentioned" ;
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
    ada:detectorType "Flat panel detector (2240 × 2240 pixels)" ;
    ada:minimumSubVolumeOverlap -9999 ;
    ada:outputDataFormatDefault "missing" ;
    ada:reconstructionAlgorithm "missing" ;
    ada:reportedPropertyTemplate [ ada:defaultReportedProperties "Density and porosity",
                "proportions, volume, size, shape and spatial distribution of internal structure" ;
            ada:reportedPropertyColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "reportedProperty" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ] ;
    ada:samplingUnitSelectionCriteriaDefault "no value available: ada:samplingUnitSelectionCriteriaDefault" ;
    ada:samplingUnitType "Whole sample (one scan per meteorite specimen: NWA 8277, NWA 6963)" ;
    ada:targetFeature "Internal structure; porosity; density contrast" ;
    ada:targetMaterialTemplate [ ada:defaultTargetMaterials "Lunar meteorite",
                "Martian meteorite" ;
            ada:targetMaterialColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "targetMaterial" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ] ;
    ada:xRaySourceConfiguration "missing" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/phaseIdentificationMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Three density regions: high, medium, low density; porosity separate" ;
    schema1:name "Phase Identification Method" ;
    schema1:valueName "phaseIdentificationMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/rotationRangeDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 360 ;
    schema1:description "360°" ;
    schema1:name "Rotation Range" ;
    schema1:valueName "rotationRangeDefault" ;
    ada:dataType "number" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/rotationStepSizeDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 4e-01 ;
    schema1:description "0.4°/step" ;
    schema1:name "Rotation Step Size" ;
    schema1:valueName "rotationStepSizeDefault" ;
    ada:dataType "number" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleDimensionsDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "~4 mm fragments" ;
    schema1:name "Sample Dimensions (L × W × H)" ;
    schema1:valueName "sampleDimensionsDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleMountingMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Polystyrene support" ;
    schema1:name "Sample Mounting Method" ;
    schema1:valueName "sampleMountingMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Adaptive (mean) thresholding" ;
    schema1:name "Segmentation Method" ;
    schema1:valueName "segmentationMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Adaptive mean threshold; total analyzed VOI for NWA 8277 = 5.39 mm³" ;
    schema1:name "Segmentation Threshold Values or Criteria" ;
    schema1:valueName "segmentationThresholdValuesOrCriteriaDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://example.org/labxctTAPP-Dias2019/instrument/XCT> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "XCT" ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "Bruker" ] ;
    schema1:model [ a schema1:ProductModel ;
            schema1:name "Bruker/Skyscan 1173" ] ;
    schema1:name "no value available: schema:name" ;
    ada:acceleratingVoltageDefault "50 kV" ;
    ada:tubeCurrentDefault "160 µA" ;
    ada:voxelSizeDefault "5.34 µm" ;
    ada:xRayPreFilterDefault "1.0 mm aluminum" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorArraySize> a schema1:PropertyValue ;
    schema1:name "Detector Array Size" ;
    schema1:propertyID <https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorArraySize> ;
    schema1:value "2240 × 2240 pixels" .


```


### labxctTAPP example Richard2019
labxctTAPP instance derived from Richard et al. 2019 (Chem. Geol.) Olivine (melt incl.) Single-volume Zeiss Xradia 510 Versa UNAM Mexico.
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
  "@id": "ex:labxctTAPP-Richard2019",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "labxct protocol — Richard2019",
  "schema:description": "labxctTAPP instance derived from Richard et al. 2019 (Chem. Geol.) Olivine (melt incl.) Single-volume Zeiss Xradia 510 Versa UNAM Mexico (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:detectorType = CCD ANDOR camera (1080 × 1080 px, 32-bit).",
  "ada:targetMaterialTemplate": {
    "ada:targetMaterialDeclaration": "Olivine phenocryst with silicate melt inclusion",
    "ada:targetMaterialColumns": [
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
      }
    ],
    "ada:defaultTargetMaterials": []
  },
  "ada:targetFeature": "Silicate melt inclusion morphology and phase volumes",
  "schema:object": [
    {
      "schema:additionalType": [
        {
          "@id": "https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample"
        }
      ],
      "schema:additionalProperty": [
        {
          "@id": "ada:parameter/labxctTAPP/sampleDimensionsDefault",
          "@type": [
            "schema:PropertyValueSpecification"
          ],
          "schema:valueName": "sampleDimensionsDefault",
          "schema:name": "Sample Dimensions (L × W × H)",
          "ada:dataType": "string",
          "ada:fieldScope": "session",
          "schema:defaultValue": "~1 mm olivine"
        }
      ],
      "@type": [
        "schema:Thing"
      ]
    }
  ],
  "ada:detectorType": "CCD ANDOR camera (1080 × 1080 px, 32-bit)",
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/labxctTAPP/detectorArraySize",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/detectorArraySize"
        }
      ],
      "schema:name": "Detector Array Size",
      "schema:value": "1080 × 1080 pixels"
    },
    {
      "@id": "ada:parameter/labxctTAPP/opticalObjective",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/opticalObjective"
        }
      ],
      "schema:name": "Optical Objective",
      "schema:value": "4.0× magnification"
    },
    {
      "@id": "ada:parameter/labxctTAPP/numberOfProjectionsDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "numberOfProjectionsDefault",
      "schema:name": "Number of Projections",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 1601
    },
    {
      "@id": "ada:parameter/labxctTAPP/exposureTimePerProjectionDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "exposureTimePerProjectionDefault",
      "schema:name": "Exposure Time per Projection",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 8,
      "schema:description": "8 s"
    },
    {
      "@id": "ada:parameter/labxctTAPP/framesAveragedPerProjectionDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "framesAveragedPerProjectionDefault",
      "schema:name": "Frames Averaged per Projection",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 200,
      "schema:description": "~200 reference (blank) images taken; number of frames averaged per projection N"
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationMethodDefault",
      "schema:name": "Segmentation Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Grayscale threshold range selection (ImageJ)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationThresholdValuesOrCriteriaDefault",
      "schema:name": "Segmentation Threshold Values or Criteria",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Threshold range selected to include all voxels of one phase while excluding adjacent phases; specific values N"
    },
    {
      "@id": "ada:parameter/labxctTAPP/phaseIdentificationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "phaseIdentificationMethodDefault",
      "schema:name": "Phase Identification Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Phase identified by grayscale contrast (vapor vs. silicate/mineral)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/outputBitDepthDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "outputBitDepthDefault",
      "schema:name": "Output Bit Depth",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "N/A"
    }
  ],
  "schema:instrument": [
    {
      "ada:toolRole": "dataReduction",
      "schema:name": "ImageJ; Avizo 9.2",
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    },
    {
      "schema:additionalType": [
        "XCT",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "ada:acceleratingVoltageDefault": "30 kV",
      "ada:voxelSizeDefault": "2.06 µm/px",
      "schema:manufacturer": {
        "schema:name": "Zeiss",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Zeiss Xradia 510 Versa",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "ada:tubeCurrentDefault": -9999,
      "ada:xRayPreFilterDefault": "no value available: ada:xRayPreFilterDefault",
      "@id": "ex:labxctTAPP-Richard2019/instrument/XCT"
    }
  ],
  "ada:reportedPropertyTemplate": {
    "ada:defaultReportedProperties": [
      "Phase volumes within the melt inclusion (glass, clinopyroxene, spinel, vapour)"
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
      "schema:termCode": "Lab XCT (nano-CT)",
      "schema:name": "Lab XCT (nano-CT)"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "Lab. de Microtomografía de Rayos X, UNAM, Mexico"
  },
  "ada:samplingUnitType": "Region of interest (individual melt inclusion) > Phase (glass, clinopyroxene, spinel, vapour)",
  "ada:analyticalMode": [
    "Single-volume"
  ],
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:description": "Separated grain or crystal — \"a single olivine phenocryst (1.0 mm large) separated from Sample A\" (p.2); epoxy mounting \"carried out after HRXCT analysis\" (Fig. 1, p.4)",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 2
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Lab-XCT analytical workflow"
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
  "ada:applicableSampleDimensionRange": "no value available: ada:applicableSampleDimensionRange",
  "ada:beamHardeningCorrectionMethod": "missing",
  "ada:minimumSubVolumeOverlap": -9999,
  "ada:outputDataFormatDefault": "missing",
  "ada:reconstructionAlgorithm": "missing",
  "ada:samplingUnitSelectionCriteriaDefault": "no value available: ada:samplingUnitSelectionCriteriaDefault",
  "ada:xRaySourceConfiguration": "missing",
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
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/XCT/tapp/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ada": "https://ada.astromat.org/metadata/",
      "ex": "https://example.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "prov": "http://www.w3.org/ns/prov#"
    }
  ],
  "@id": "ex:labxctTAPP-Richard2019",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "labxct protocol \u2014 Richard2019",
  "schema:description": "labxctTAPP instance derived from Richard et al. 2019 (Chem. Geol.) Olivine (melt incl.) Single-volume Zeiss Xradia 510 Versa UNAM Mexico (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:detectorType = CCD ANDOR camera (1080 \u00d7 1080 px, 32-bit).",
  "ada:targetMaterialTemplate": {
    "ada:targetMaterialDeclaration": "Olivine phenocryst with silicate melt inclusion",
    "ada:targetMaterialColumns": [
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
      }
    ],
    "ada:defaultTargetMaterials": []
  },
  "ada:targetFeature": "Silicate melt inclusion morphology and phase volumes",
  "schema:object": [
    {
      "schema:additionalType": [
        {
          "@id": "https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample"
        }
      ],
      "schema:additionalProperty": [
        {
          "@id": "ada:parameter/labxctTAPP/sampleDimensionsDefault",
          "@type": [
            "schema:PropertyValueSpecification"
          ],
          "schema:valueName": "sampleDimensionsDefault",
          "schema:name": "Sample Dimensions (L \u00d7 W \u00d7 H)",
          "ada:dataType": "string",
          "ada:fieldScope": "session",
          "schema:defaultValue": "~1 mm olivine"
        }
      ],
      "@type": [
        "schema:Thing"
      ]
    }
  ],
  "ada:detectorType": "CCD ANDOR camera (1080 \u00d7 1080 px, 32-bit)",
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/labxctTAPP/detectorArraySize",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/detectorArraySize"
        }
      ],
      "schema:name": "Detector Array Size",
      "schema:value": "1080 \u00d7 1080 pixels"
    },
    {
      "@id": "ada:parameter/labxctTAPP/opticalObjective",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/opticalObjective"
        }
      ],
      "schema:name": "Optical Objective",
      "schema:value": "4.0\u00d7 magnification"
    },
    {
      "@id": "ada:parameter/labxctTAPP/numberOfProjectionsDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "numberOfProjectionsDefault",
      "schema:name": "Number of Projections",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 1601
    },
    {
      "@id": "ada:parameter/labxctTAPP/exposureTimePerProjectionDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "exposureTimePerProjectionDefault",
      "schema:name": "Exposure Time per Projection",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 8,
      "schema:description": "8 s"
    },
    {
      "@id": "ada:parameter/labxctTAPP/framesAveragedPerProjectionDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "framesAveragedPerProjectionDefault",
      "schema:name": "Frames Averaged per Projection",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 200,
      "schema:description": "~200 reference (blank) images taken; number of frames averaged per projection N"
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationMethodDefault",
      "schema:name": "Segmentation Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Grayscale threshold range selection (ImageJ)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationThresholdValuesOrCriteriaDefault",
      "schema:name": "Segmentation Threshold Values or Criteria",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Threshold range selected to include all voxels of one phase while excluding adjacent phases; specific values N"
    },
    {
      "@id": "ada:parameter/labxctTAPP/phaseIdentificationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "phaseIdentificationMethodDefault",
      "schema:name": "Phase Identification Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Phase identified by grayscale contrast (vapor vs. silicate/mineral)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/outputBitDepthDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "outputBitDepthDefault",
      "schema:name": "Output Bit Depth",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "N/A"
    }
  ],
  "schema:instrument": [
    {
      "ada:toolRole": "dataReduction",
      "schema:name": "ImageJ; Avizo 9.2",
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    },
    {
      "schema:additionalType": [
        "XCT",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "ada:acceleratingVoltageDefault": "30 kV",
      "ada:voxelSizeDefault": "2.06 \u00b5m/px",
      "schema:manufacturer": {
        "schema:name": "Zeiss",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Zeiss Xradia 510 Versa",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "ada:tubeCurrentDefault": -9999,
      "ada:xRayPreFilterDefault": "no value available: ada:xRayPreFilterDefault",
      "@id": "ex:labxctTAPP-Richard2019/instrument/XCT"
    }
  ],
  "ada:reportedPropertyTemplate": {
    "ada:defaultReportedProperties": [
      "Phase volumes within the melt inclusion (glass, clinopyroxene, spinel, vapour)"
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
      "schema:termCode": "Lab XCT (nano-CT)",
      "schema:name": "Lab XCT (nano-CT)"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "Lab. de Microtomograf\u00eda de Rayos X, UNAM, Mexico"
  },
  "ada:samplingUnitType": "Region of interest (individual melt inclusion) > Phase (glass, clinopyroxene, spinel, vapour)",
  "ada:analyticalMode": [
    "Single-volume"
  ],
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:description": "Separated grain or crystal \u2014 \"a single olivine phenocryst (1.0 mm large) separated from Sample A\" (p.2); epoxy mounting \"carried out after HRXCT analysis\" (Fig. 1, p.4)",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 2
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Lab-XCT analytical workflow"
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
  "ada:applicableSampleDimensionRange": "no value available: ada:applicableSampleDimensionRange",
  "ada:beamHardeningCorrectionMethod": "missing",
  "ada:minimumSubVolumeOverlap": -9999,
  "ada:outputDataFormatDefault": "missing",
  "ada:reconstructionAlgorithm": "missing",
  "ada:samplingUnitSelectionCriteriaDefault": "no value available: ada:samplingUnitSelectionCriteriaDefault",
  "ada:xRaySourceConfiguration": "missing",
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

ex:labxctTAPP-Richard2019 a schema1:Action,
        schema1:HowTo,
        prov:Plan,
        ada:TAPPDefinition,
        bios:LabProtocol ;
    schema1:actionProcess [ a schema1:HowTo ;
            schema1:name "Lab-XCT analytical workflow" ;
            schema1:step [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "Separated grain or crystal — \"a single olivine phenocryst (1.0 mm large) separated from Sample A\" (p.2); epoxy mounting \"carried out after HRXCT analysis\" (Fig. 1, p.4)" ;
                    schema1:name "Sample preparation" ;
                    schema1:position 1 ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:name "Data processing" ;
                    schema1:position 2 ] ] ;
    schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorArraySize>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/exposureTimePerProjectionDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/framesAveragedPerProjectionDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/numberOfProjectionsDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/opticalObjective>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/outputBitDepthDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/phaseIdentificationMethodDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationMethodDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault> ;
    schema1:datePublished "no value available: schema:datePublished" ;
    schema1:description "labxctTAPP instance derived from Richard et al. 2019 (Chem. Geol.) Olivine (melt incl.) Single-volume Zeiss Xradia 510 Versa UNAM Mexico (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:detectorType = CCD ANDOR camera (1080 × 1080 px, 32-bit)." ;
    schema1:instrument [ a schema1:SoftwareApplication ;
            schema1:additionalType <https://www.wikidata.org/entity/Q7397> ;
            schema1:name "ImageJ; Avizo 9.2" ;
            ada:toolRole "dataReduction" ],
        <https://example.org/labxctTAPP-Richard2019/instrument/XCT> ;
    schema1:location [ a schema1:Place ;
            schema1:name "Lab. de Microtomografía de Rayos X, UNAM, Mexico" ] ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:name "Lab XCT (nano-CT)" ;
            schema1:termCode "Lab XCT (nano-CT)" ] ;
    schema1:name "labxct protocol — Richard2019" ;
    schema1:object [ a schema1:Thing ;
            schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleDimensionsDefault> ;
            schema1:additionalType <https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample> ] ;
    schema1:variableMeasured [ schema1:defaultValue "no value available: schema:defaultValue" ;
            schema1:name "Calibration Factor and Determination Method" ] ;
    ada:analyticalMode "Single-volume" ;
    ada:applicableSampleDimensionRange "no value available: ada:applicableSampleDimensionRange" ;
    ada:beamHardeningCorrectionMethod "missing" ;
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
    ada:detectorType "CCD ANDOR camera (1080 × 1080 px, 32-bit)" ;
    ada:minimumSubVolumeOverlap -9999 ;
    ada:outputDataFormatDefault "missing" ;
    ada:reconstructionAlgorithm "missing" ;
    ada:reportedPropertyTemplate [ ada:defaultReportedProperties "Phase volumes within the melt inclusion (glass, clinopyroxene, spinel, vapour)" ;
            ada:reportedPropertyColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "reportedProperty" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ] ;
    ada:samplingUnitSelectionCriteriaDefault "no value available: ada:samplingUnitSelectionCriteriaDefault" ;
    ada:samplingUnitType "Region of interest (individual melt inclusion) > Phase (glass, clinopyroxene, spinel, vapour)" ;
    ada:targetFeature "Silicate melt inclusion morphology and phase volumes" ;
    ada:targetMaterialTemplate [ ada:targetMaterialColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "targetMaterial" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ;
            ada:targetMaterialDeclaration "Olivine phenocryst with silicate melt inclusion" ] ;
    ada:xRaySourceConfiguration "missing" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/exposureTimePerProjectionDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 8 ;
    schema1:description "8 s" ;
    schema1:name "Exposure Time per Projection" ;
    schema1:valueName "exposureTimePerProjectionDefault" ;
    ada:dataType "number" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/framesAveragedPerProjectionDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 200 ;
    schema1:description "~200 reference (blank) images taken; number of frames averaged per projection N" ;
    schema1:name "Frames Averaged per Projection" ;
    schema1:valueName "framesAveragedPerProjectionDefault" ;
    ada:dataType "integer" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/numberOfProjectionsDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 1601 ;
    schema1:name "Number of Projections" ;
    schema1:valueName "numberOfProjectionsDefault" ;
    ada:dataType "integer" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/outputBitDepthDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "N/A" ;
    schema1:name "Output Bit Depth" ;
    schema1:valueName "outputBitDepthDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/phaseIdentificationMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Phase identified by grayscale contrast (vapor vs. silicate/mineral)" ;
    schema1:name "Phase Identification Method" ;
    schema1:valueName "phaseIdentificationMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleDimensionsDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "~1 mm olivine" ;
    schema1:name "Sample Dimensions (L × W × H)" ;
    schema1:valueName "sampleDimensionsDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Grayscale threshold range selection (ImageJ)" ;
    schema1:name "Segmentation Method" ;
    schema1:valueName "segmentationMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Threshold range selected to include all voxels of one phase while excluding adjacent phases; specific values N" ;
    schema1:name "Segmentation Threshold Values or Criteria" ;
    schema1:valueName "segmentationThresholdValuesOrCriteriaDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://example.org/labxctTAPP-Richard2019/instrument/XCT> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "XCT" ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "Zeiss" ] ;
    schema1:model [ a schema1:ProductModel ;
            schema1:name "Zeiss Xradia 510 Versa" ] ;
    schema1:name "no value available: schema:name" ;
    ada:acceleratingVoltageDefault "30 kV" ;
    ada:tubeCurrentDefault -9999 ;
    ada:voxelSizeDefault "2.06 µm/px" ;
    ada:xRayPreFilterDefault "no value available: ada:xRayPreFilterDefault" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorArraySize> a schema1:PropertyValue ;
    schema1:name "Detector Array Size" ;
    schema1:propertyID <https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorArraySize> ;
    schema1:value "1080 × 1080 pixels" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/opticalObjective> a schema1:PropertyValue ;
    schema1:name "Optical Objective" ;
    schema1:propertyID <https://ada.astromat.org/metadata/parameter/labxctTAPP/opticalObjective> ;
    schema1:value "4.0× magnification" .


```


### labxctTAPP example Richard2019-2
labxctTAPP instance derived from Richard et al. 2019 (Chem. Geol.) Synthetic quartz (fluid incl.) Whole sample (low-res) Nikon XTH 320/225 U. Strathclyde.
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
  "@id": "ex:labxctTAPP-Richard2019-2",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "labxct protocol — Richard2019-2",
  "schema:description": "labxctTAPP instance derived from Richard et al. 2019 (Chem. Geol.) Synthetic quartz (fluid incl.) Whole sample (low-res) Nikon XTH 320/225 U. Strathclyde (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:xRaySourceConfiguration = Microfocus multi-metal target (225 kV); ada:detectorType = Flat panel photodetector (2000 × 2000 px, cell size 0.2 × 0.2 mm); ada:beamHardeningCorrectionMethod = None (conditions did not saturate detector; not required).",
  "ada:targetMaterialTemplate": {
    "ada:targetMaterialDeclaration": "Synthetic quartz monocrystal with aqueous fluid inclusions",
    "ada:targetMaterialColumns": [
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
      }
    ],
    "ada:defaultTargetMaterials": []
  },
  "ada:targetFeature": "Fluid inclusion morphology and phase volumes",
  "schema:object": [
    {
      "schema:additionalType": [
        {
          "@id": "https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample"
        }
      ],
      "schema:additionalProperty": [
        {
          "@id": "ada:parameter/labxctTAPP/sampleDimensionsDefault",
          "@type": [
            "schema:PropertyValueSpecification"
          ],
          "schema:valueName": "sampleDimensionsDefault",
          "schema:name": "Sample Dimensions (L × W × H)",
          "ada:dataType": "string",
          "ada:fieldScope": "session",
          "schema:defaultValue": "3 × 5 × 2 cm"
        },
        {
          "@id": "ada:parameter/module/SamplingUnitSelection/preAnalysisImagingAndScreeningDefault",
          "@type": [
            "schema:PropertyValueSpecification"
          ],
          "schema:valueName": "preAnalysisImagingAndScreeningDefault",
          "schema:name": "Pre-Analysis Imaging and Screening",
          "ada:dataType": "string",
          "ada:fieldScope": "session",
          "schema:defaultValue": "Optical photography of the sample showing the fluid inclusion array, with inclusions numbered for correspondence with the HRXCT reconstruction (Fig. 2)"
        }
      ],
      "@type": [
        "schema:Thing"
      ]
    }
  ],
  "ada:xRaySourceConfiguration": "Microfocus multi-metal target (225 kV)",
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/labxctTAPP/xRayTubeAnodeMaterial",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/xRayTubeAnodeMaterial"
        }
      ],
      "schema:name": "X-ray Tube Anode Material",
      "schema:value": "Silver (for Sample B)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/detectorArraySize",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/detectorArraySize"
        }
      ],
      "schema:name": "Detector Array Size",
      "schema:value": "2000 × 2000 pixels"
    },
    {
      "@id": "ada:parameter/labxctTAPP/detectorPixelSize",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/detectorPixelSize"
        }
      ],
      "schema:name": "Detector Pixel Size",
      "schema:value": 0.2,
      "schema:unitText": "no value available: unnamed property",
      "schema:description": "0.2 × 0.2 mm cell size"
    },
    {
      "@id": "ada:parameter/labxctTAPP/xRayPowerDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "xRayPowerDefault",
      "schema:name": "X-ray Power",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 11.4,
      "schema:description": "11.4 W"
    },
    {
      "@id": "ada:parameter/labxctTAPP/numberOfProjectionsDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "numberOfProjectionsDefault",
      "schema:name": "Number of Projections",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 3141
    },
    {
      "@id": "ada:parameter/labxctTAPP/exposureTimePerProjectionDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "exposureTimePerProjectionDefault",
      "schema:name": "Exposure Time per Projection",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 0.708,
      "schema:description": "0.708 s"
    },
    {
      "@id": "ada:parameter/labxctTAPP/framesAveragedPerProjectionDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "framesAveragedPerProjectionDefault",
      "schema:name": "Frames Averaged per Projection",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 1,
      "schema:description": "1 frame per projection"
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationMethodDefault",
      "schema:name": "Segmentation Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Manual grayscale threshold"
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationThresholdValuesOrCriteriaDefault",
      "schema:name": "Segmentation Threshold Values or Criteria",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Manual threshold: vapor = darker, liquid = brighter pixels; specific values N"
    },
    {
      "@id": "ada:parameter/labxctTAPP/phaseIdentificationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "phaseIdentificationMethodDefault",
      "schema:name": "Phase Identification Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Phase identified by grayscale contrast (vapor darker, liquid brighter)"
    }
  ],
  "ada:detectorType": "Flat panel photodetector (2000 × 2000 px, cell size 0.2 × 0.2 mm)",
  "schema:instrument": [
    {
      "ada:toolRole": "dataReduction",
      "schema:name": "Avizo 9.2.0",
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    },
    {
      "schema:additionalType": [
        "XCT",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "ada:acceleratingVoltageDefault": "160 kV",
      "ada:tubeCurrentDefault": "71 µA (Ag target)",
      "ada:xRayPreFilterDefault": "None (conditions did not require filtering)",
      "ada:voxelSizeDefault": "25 µm",
      "schema:manufacturer": {
        "schema:name": "Nikon",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Nikon XTH 320/225",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "@id": "ex:labxctTAPP-Richard2019-2/instrument/XCT"
    }
  ],
  "ada:samplingUnitSelectionCriteriaDefault": "No sectioning was carried out prior to HRXCT scanning; Sample B was scanned entirely",
  "ada:beamHardeningCorrectionMethod": "None (conditions did not saturate detector; not required)",
  "ada:reportedPropertyTemplate": {
    "ada:defaultReportedProperties": [
      "Total fluid inclusion volume (mm3)",
      "vapour volume (mm3)",
      "liquid volume (mm3)",
      "vapour volumetric fraction phi_vap (%)"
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
      "schema:termCode": "Lab XCT",
      "schema:name": "Lab XCT"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "U. Strathclyde, Glasgow, UK"
  },
  "ada:samplingUnitType": "Region of interest (individual fluid inclusion) > Phase (vapour, liquid)",
  "ada:analyticalMode": [
    "Single-volume"
  ],
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:description": "Bulk specimen or fragment (as received) — Sample B, a 3 × 5 × 2 cm synthetic quartz monocrystal: \"No sectioning was carried out prior to HRXCT scanning\" (p.2)",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 2
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Lab-XCT analytical workflow"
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
  "ada:applicableSampleDimensionRange": "no value available: ada:applicableSampleDimensionRange",
  "ada:minimumSubVolumeOverlap": -9999,
  "ada:outputDataFormatDefault": "missing",
  "ada:reconstructionAlgorithm": "missing",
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
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/XCT/tapp/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ada": "https://ada.astromat.org/metadata/",
      "ex": "https://example.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "prov": "http://www.w3.org/ns/prov#"
    }
  ],
  "@id": "ex:labxctTAPP-Richard2019-2",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "labxct protocol \u2014 Richard2019-2",
  "schema:description": "labxctTAPP instance derived from Richard et al. 2019 (Chem. Geol.) Synthetic quartz (fluid incl.) Whole sample (low-res) Nikon XTH 320/225 U. Strathclyde (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:xRaySourceConfiguration = Microfocus multi-metal target (225 kV); ada:detectorType = Flat panel photodetector (2000 \u00d7 2000 px, cell size 0.2 \u00d7 0.2 mm); ada:beamHardeningCorrectionMethod = None (conditions did not saturate detector; not required).",
  "ada:targetMaterialTemplate": {
    "ada:targetMaterialDeclaration": "Synthetic quartz monocrystal with aqueous fluid inclusions",
    "ada:targetMaterialColumns": [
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
      }
    ],
    "ada:defaultTargetMaterials": []
  },
  "ada:targetFeature": "Fluid inclusion morphology and phase volumes",
  "schema:object": [
    {
      "schema:additionalType": [
        {
          "@id": "https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample"
        }
      ],
      "schema:additionalProperty": [
        {
          "@id": "ada:parameter/labxctTAPP/sampleDimensionsDefault",
          "@type": [
            "schema:PropertyValueSpecification"
          ],
          "schema:valueName": "sampleDimensionsDefault",
          "schema:name": "Sample Dimensions (L \u00d7 W \u00d7 H)",
          "ada:dataType": "string",
          "ada:fieldScope": "session",
          "schema:defaultValue": "3 \u00d7 5 \u00d7 2 cm"
        },
        {
          "@id": "ada:parameter/module/SamplingUnitSelection/preAnalysisImagingAndScreeningDefault",
          "@type": [
            "schema:PropertyValueSpecification"
          ],
          "schema:valueName": "preAnalysisImagingAndScreeningDefault",
          "schema:name": "Pre-Analysis Imaging and Screening",
          "ada:dataType": "string",
          "ada:fieldScope": "session",
          "schema:defaultValue": "Optical photography of the sample showing the fluid inclusion array, with inclusions numbered for correspondence with the HRXCT reconstruction (Fig. 2)"
        }
      ],
      "@type": [
        "schema:Thing"
      ]
    }
  ],
  "ada:xRaySourceConfiguration": "Microfocus multi-metal target (225 kV)",
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/labxctTAPP/xRayTubeAnodeMaterial",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/xRayTubeAnodeMaterial"
        }
      ],
      "schema:name": "X-ray Tube Anode Material",
      "schema:value": "Silver (for Sample B)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/detectorArraySize",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/detectorArraySize"
        }
      ],
      "schema:name": "Detector Array Size",
      "schema:value": "2000 \u00d7 2000 pixels"
    },
    {
      "@id": "ada:parameter/labxctTAPP/detectorPixelSize",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/detectorPixelSize"
        }
      ],
      "schema:name": "Detector Pixel Size",
      "schema:value": 0.2,
      "schema:unitText": "no value available: unnamed property",
      "schema:description": "0.2 \u00d7 0.2 mm cell size"
    },
    {
      "@id": "ada:parameter/labxctTAPP/xRayPowerDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "xRayPowerDefault",
      "schema:name": "X-ray Power",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 11.4,
      "schema:description": "11.4 W"
    },
    {
      "@id": "ada:parameter/labxctTAPP/numberOfProjectionsDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "numberOfProjectionsDefault",
      "schema:name": "Number of Projections",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 3141
    },
    {
      "@id": "ada:parameter/labxctTAPP/exposureTimePerProjectionDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "exposureTimePerProjectionDefault",
      "schema:name": "Exposure Time per Projection",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 0.708,
      "schema:description": "0.708 s"
    },
    {
      "@id": "ada:parameter/labxctTAPP/framesAveragedPerProjectionDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "framesAveragedPerProjectionDefault",
      "schema:name": "Frames Averaged per Projection",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 1,
      "schema:description": "1 frame per projection"
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationMethodDefault",
      "schema:name": "Segmentation Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Manual grayscale threshold"
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationThresholdValuesOrCriteriaDefault",
      "schema:name": "Segmentation Threshold Values or Criteria",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Manual threshold: vapor = darker, liquid = brighter pixels; specific values N"
    },
    {
      "@id": "ada:parameter/labxctTAPP/phaseIdentificationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "phaseIdentificationMethodDefault",
      "schema:name": "Phase Identification Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Phase identified by grayscale contrast (vapor darker, liquid brighter)"
    }
  ],
  "ada:detectorType": "Flat panel photodetector (2000 \u00d7 2000 px, cell size 0.2 \u00d7 0.2 mm)",
  "schema:instrument": [
    {
      "ada:toolRole": "dataReduction",
      "schema:name": "Avizo 9.2.0",
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    },
    {
      "schema:additionalType": [
        "XCT",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "ada:acceleratingVoltageDefault": "160 kV",
      "ada:tubeCurrentDefault": "71 \u00b5A (Ag target)",
      "ada:xRayPreFilterDefault": "None (conditions did not require filtering)",
      "ada:voxelSizeDefault": "25 \u00b5m",
      "schema:manufacturer": {
        "schema:name": "Nikon",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Nikon XTH 320/225",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "@id": "ex:labxctTAPP-Richard2019-2/instrument/XCT"
    }
  ],
  "ada:samplingUnitSelectionCriteriaDefault": "No sectioning was carried out prior to HRXCT scanning; Sample B was scanned entirely",
  "ada:beamHardeningCorrectionMethod": "None (conditions did not saturate detector; not required)",
  "ada:reportedPropertyTemplate": {
    "ada:defaultReportedProperties": [
      "Total fluid inclusion volume (mm3)",
      "vapour volume (mm3)",
      "liquid volume (mm3)",
      "vapour volumetric fraction phi_vap (%)"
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
      "schema:termCode": "Lab XCT",
      "schema:name": "Lab XCT"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "U. Strathclyde, Glasgow, UK"
  },
  "ada:samplingUnitType": "Region of interest (individual fluid inclusion) > Phase (vapour, liquid)",
  "ada:analyticalMode": [
    "Single-volume"
  ],
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:description": "Bulk specimen or fragment (as received) \u2014 Sample B, a 3 \u00d7 5 \u00d7 2 cm synthetic quartz monocrystal: \"No sectioning was carried out prior to HRXCT scanning\" (p.2)",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 2
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Lab-XCT analytical workflow"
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
  "ada:applicableSampleDimensionRange": "no value available: ada:applicableSampleDimensionRange",
  "ada:minimumSubVolumeOverlap": -9999,
  "ada:outputDataFormatDefault": "missing",
  "ada:reconstructionAlgorithm": "missing",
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

ex:labxctTAPP-Richard2019-2 a schema1:Action,
        schema1:HowTo,
        prov:Plan,
        ada:TAPPDefinition,
        bios:LabProtocol ;
    schema1:actionProcess [ a schema1:HowTo ;
            schema1:name "Lab-XCT analytical workflow" ;
            schema1:step [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "Bulk specimen or fragment (as received) — Sample B, a 3 × 5 × 2 cm synthetic quartz monocrystal: \"No sectioning was carried out prior to HRXCT scanning\" (p.2)" ;
                    schema1:name "Sample preparation" ;
                    schema1:position 1 ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:name "Data processing" ;
                    schema1:position 2 ] ] ;
    schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorArraySize>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorPixelSize>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/exposureTimePerProjectionDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/framesAveragedPerProjectionDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/numberOfProjectionsDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/phaseIdentificationMethodDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationMethodDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayPowerDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayTubeAnodeMaterial> ;
    schema1:datePublished "no value available: schema:datePublished" ;
    schema1:description "labxctTAPP instance derived from Richard et al. 2019 (Chem. Geol.) Synthetic quartz (fluid incl.) Whole sample (low-res) Nikon XTH 320/225 U. Strathclyde (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:xRaySourceConfiguration = Microfocus multi-metal target (225 kV); ada:detectorType = Flat panel photodetector (2000 × 2000 px, cell size 0.2 × 0.2 mm); ada:beamHardeningCorrectionMethod = None (conditions did not saturate detector; not required)." ;
    schema1:instrument [ a schema1:SoftwareApplication ;
            schema1:additionalType <https://www.wikidata.org/entity/Q7397> ;
            schema1:name "Avizo 9.2.0" ;
            ada:toolRole "dataReduction" ],
        <https://example.org/labxctTAPP-Richard2019-2/instrument/XCT> ;
    schema1:location [ a schema1:Place ;
            schema1:name "U. Strathclyde, Glasgow, UK" ] ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:name "Lab XCT" ;
            schema1:termCode "Lab XCT" ] ;
    schema1:name "labxct protocol — Richard2019-2" ;
    schema1:object [ a schema1:Thing ;
            schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleDimensionsDefault>,
                <https://ada.astromat.org/metadata/parameter/module/SamplingUnitSelection/preAnalysisImagingAndScreeningDefault> ;
            schema1:additionalType <https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample> ] ;
    schema1:variableMeasured [ schema1:defaultValue "no value available: schema:defaultValue" ;
            schema1:name "Calibration Factor and Determination Method" ] ;
    ada:analyticalMode "Single-volume" ;
    ada:applicableSampleDimensionRange "no value available: ada:applicableSampleDimensionRange" ;
    ada:beamHardeningCorrectionMethod "None (conditions did not saturate detector; not required)" ;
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
    ada:detectorType "Flat panel photodetector (2000 × 2000 px, cell size 0.2 × 0.2 mm)" ;
    ada:minimumSubVolumeOverlap -9999 ;
    ada:outputDataFormatDefault "missing" ;
    ada:reconstructionAlgorithm "missing" ;
    ada:reportedPropertyTemplate [ ada:defaultReportedProperties "Total fluid inclusion volume (mm3)",
                "liquid volume (mm3)",
                "vapour volume (mm3)",
                "vapour volumetric fraction phi_vap (%)" ;
            ada:reportedPropertyColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "reportedProperty" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ] ;
    ada:samplingUnitSelectionCriteriaDefault "No sectioning was carried out prior to HRXCT scanning; Sample B was scanned entirely" ;
    ada:samplingUnitType "Region of interest (individual fluid inclusion) > Phase (vapour, liquid)" ;
    ada:targetFeature "Fluid inclusion morphology and phase volumes" ;
    ada:targetMaterialTemplate [ ada:targetMaterialColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "targetMaterial" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ;
            ada:targetMaterialDeclaration "Synthetic quartz monocrystal with aqueous fluid inclusions" ] ;
    ada:xRaySourceConfiguration "Microfocus multi-metal target (225 kV)" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/exposureTimePerProjectionDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 7.08e-01 ;
    schema1:description "0.708 s" ;
    schema1:name "Exposure Time per Projection" ;
    schema1:valueName "exposureTimePerProjectionDefault" ;
    ada:dataType "number" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/framesAveragedPerProjectionDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 1 ;
    schema1:description "1 frame per projection" ;
    schema1:name "Frames Averaged per Projection" ;
    schema1:valueName "framesAveragedPerProjectionDefault" ;
    ada:dataType "integer" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/numberOfProjectionsDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 3141 ;
    schema1:name "Number of Projections" ;
    schema1:valueName "numberOfProjectionsDefault" ;
    ada:dataType "integer" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/phaseIdentificationMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Phase identified by grayscale contrast (vapor darker, liquid brighter)" ;
    schema1:name "Phase Identification Method" ;
    schema1:valueName "phaseIdentificationMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleDimensionsDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "3 × 5 × 2 cm" ;
    schema1:name "Sample Dimensions (L × W × H)" ;
    schema1:valueName "sampleDimensionsDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Manual grayscale threshold" ;
    schema1:name "Segmentation Method" ;
    schema1:valueName "segmentationMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Manual threshold: vapor = darker, liquid = brighter pixels; specific values N" ;
    schema1:name "Segmentation Threshold Values or Criteria" ;
    schema1:valueName "segmentationThresholdValuesOrCriteriaDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayPowerDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 1.14e+01 ;
    schema1:description "11.4 W" ;
    schema1:name "X-ray Power" ;
    schema1:valueName "xRayPowerDefault" ;
    ada:dataType "number" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/module/SamplingUnitSelection/preAnalysisImagingAndScreeningDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Optical photography of the sample showing the fluid inclusion array, with inclusions numbered for correspondence with the HRXCT reconstruction (Fig. 2)" ;
    schema1:name "Pre-Analysis Imaging and Screening" ;
    schema1:valueName "preAnalysisImagingAndScreeningDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://example.org/labxctTAPP-Richard2019-2/instrument/XCT> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "XCT" ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "Nikon" ] ;
    schema1:model [ a schema1:ProductModel ;
            schema1:name "Nikon XTH 320/225" ] ;
    schema1:name "no value available: schema:name" ;
    ada:acceleratingVoltageDefault "160 kV" ;
    ada:tubeCurrentDefault "71 µA (Ag target)" ;
    ada:voxelSizeDefault "25 µm" ;
    ada:xRayPreFilterDefault "None (conditions did not require filtering)" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorArraySize> a schema1:PropertyValue ;
    schema1:name "Detector Array Size" ;
    schema1:propertyID <https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorArraySize> ;
    schema1:value "2000 × 2000 pixels" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorPixelSize> a schema1:PropertyValue ;
    schema1:description "0.2 × 0.2 mm cell size" ;
    schema1:name "Detector Pixel Size" ;
    schema1:propertyID <https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorPixelSize> ;
    schema1:unitText "no value available: unnamed property" ;
    schema1:value 2e-01 .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayTubeAnodeMaterial> a schema1:PropertyValue ;
    schema1:name "X-ray Tube Anode Material" ;
    schema1:propertyID <https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayTubeAnodeMaterial> ;
    schema1:value "Silver (for Sample B)" .


```


### labxctTAPP example Richard2019-3
labxctTAPP instance derived from Richard et al. 2019 (Chem. Geol.) Synthetic quartz (fluid incl.) ROI scan (high-res) Nikon XTH 320/225 U. Strathclyde.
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
  "@id": "ex:labxctTAPP-Richard2019-3",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "labxct protocol — Richard2019-3",
  "schema:description": "labxctTAPP instance derived from Richard et al. 2019 (Chem. Geol.) Synthetic quartz (fluid incl.) ROI scan (high-res) Nikon XTH 320/225 U. Strathclyde (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:xRaySourceConfiguration = Microfocus multi-metal target (225 kV); ada:detectorType = Flat panel photodetector (2000 × 2000 px, cell size 0.2 × 0.2 mm); ada:beamHardeningCorrectionMethod = None (conditions did not saturate detector; not required).",
  "ada:targetMaterialTemplate": {
    "ada:targetMaterialDeclaration": "Synthetic quartz monocrystal with aqueous fluid inclusions",
    "ada:targetMaterialColumns": [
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
      }
    ],
    "ada:defaultTargetMaterials": []
  },
  "ada:targetFeature": "Fluid inclusion morphology and phase volumes",
  "schema:object": [
    {
      "schema:additionalType": [
        {
          "@id": "https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample"
        }
      ],
      "schema:additionalProperty": [
        {
          "@id": "ada:parameter/labxctTAPP/sampleDimensionsDefault",
          "@type": [
            "schema:PropertyValueSpecification"
          ],
          "schema:valueName": "sampleDimensionsDefault",
          "schema:name": "Sample Dimensions (L × W × H)",
          "ada:dataType": "string",
          "ada:fieldScope": "session",
          "schema:defaultValue": "3 × 5 × 2 cm"
        },
        {
          "@id": "ada:parameter/module/SamplingUnitSelection/preAnalysisImagingAndScreeningDefault",
          "@type": [
            "schema:PropertyValueSpecification"
          ],
          "schema:valueName": "preAnalysisImagingAndScreeningDefault",
          "schema:name": "Pre-Analysis Imaging and Screening",
          "ada:dataType": "string",
          "ada:fieldScope": "session",
          "schema:defaultValue": "Optical photography identifying the fluid inclusion array; inclusion #3 targeted for the high-resolution region-of-interest scan (Fig. 2)"
        }
      ],
      "@type": [
        "schema:Thing"
      ]
    }
  ],
  "ada:xRaySourceConfiguration": "Microfocus multi-metal target (225 kV)",
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/labxctTAPP/xRayTubeAnodeMaterial",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/xRayTubeAnodeMaterial"
        }
      ],
      "schema:name": "X-ray Tube Anode Material",
      "schema:value": "Silver (for Sample B)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/detectorArraySize",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/detectorArraySize"
        }
      ],
      "schema:name": "Detector Array Size",
      "schema:value": "2000 × 2000 pixels"
    },
    {
      "@id": "ada:parameter/labxctTAPP/detectorPixelSize",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/detectorPixelSize"
        }
      ],
      "schema:name": "Detector Pixel Size",
      "schema:value": 0.2,
      "schema:unitText": "no value available: unnamed property",
      "schema:description": "0.2 × 0.2 mm cell size"
    },
    {
      "@id": "ada:parameter/labxctTAPP/xRayPowerDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "xRayPowerDefault",
      "schema:name": "X-ray Power",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 7.4,
      "schema:description": "7.4 W"
    },
    {
      "@id": "ada:parameter/labxctTAPP/numberOfProjectionsDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "numberOfProjectionsDefault",
      "schema:name": "Number of Projections",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 3141
    },
    {
      "@id": "ada:parameter/labxctTAPP/exposureTimePerProjectionDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "exposureTimePerProjectionDefault",
      "schema:name": "Exposure Time per Projection",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 1.415,
      "schema:description": "1.415 s"
    },
    {
      "@id": "ada:parameter/labxctTAPP/framesAveragedPerProjectionDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "framesAveragedPerProjectionDefault",
      "schema:name": "Frames Averaged per Projection",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 1,
      "schema:description": "1 frame per projection"
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationMethodDefault",
      "schema:name": "Segmentation Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Manual grayscale threshold"
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationThresholdValuesOrCriteriaDefault",
      "schema:name": "Segmentation Threshold Values or Criteria",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Manual threshold: vapor = darker, liquid = brighter pixels; specific values N"
    },
    {
      "@id": "ada:parameter/labxctTAPP/phaseIdentificationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "phaseIdentificationMethodDefault",
      "schema:name": "Phase Identification Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Phase identified by grayscale contrast (vapor darker, liquid brighter)"
    }
  ],
  "ada:detectorType": "Flat panel photodetector (2000 × 2000 px, cell size 0.2 × 0.2 mm)",
  "schema:instrument": [
    {
      "ada:toolRole": "dataReduction",
      "schema:name": "Avizo 9.2.0",
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    },
    {
      "schema:additionalType": [
        "XCT",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "ada:acceleratingVoltageDefault": "160 kV",
      "ada:tubeCurrentDefault": "46 µA (Ag target)",
      "ada:xRayPreFilterDefault": "None (conditions did not require filtering)",
      "ada:voxelSizeDefault": "7.7 µm",
      "schema:manufacturer": {
        "schema:name": "Nikon",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Nikon XTH 320/225",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "@id": "ex:labxctTAPP-Richard2019-3/instrument/XCT"
    }
  ],
  "ada:samplingUnitSelectionCriteriaDefault": "1.4 x 1.4 x 1.4 mm region of interest containing fluid inclusion #3, scanned at higher resolution after the whole-sample scan",
  "ada:beamHardeningCorrectionMethod": "None (conditions did not saturate detector; not required)",
  "ada:reportedPropertyTemplate": {
    "ada:defaultReportedProperties": [
      "Total fluid inclusion volume (mm3)",
      "vapour volume (mm3)",
      "liquid volume (mm3)",
      "vapour volumetric fraction phi_vap (%)"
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
      "schema:termCode": "Lab XCT",
      "schema:name": "Lab XCT"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "U. Strathclyde, Glasgow, UK"
  },
  "ada:samplingUnitType": "Region of interest (individual fluid inclusion) > Phase (vapour, liquid)",
  "ada:analyticalMode": [
    "Single-volume"
  ],
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:description": "Bulk specimen or fragment (as received) — Sample B, a 3 × 5 × 2 cm synthetic quartz monocrystal: \"No sectioning was carried out prior to HRXCT scanning\" (p.2)",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 2
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Lab-XCT analytical workflow"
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
  "ada:applicableSampleDimensionRange": "no value available: ada:applicableSampleDimensionRange",
  "ada:minimumSubVolumeOverlap": -9999,
  "ada:outputDataFormatDefault": "missing",
  "ada:reconstructionAlgorithm": "missing",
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
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/XCT/tapp/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ada": "https://ada.astromat.org/metadata/",
      "ex": "https://example.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "prov": "http://www.w3.org/ns/prov#"
    }
  ],
  "@id": "ex:labxctTAPP-Richard2019-3",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "labxct protocol \u2014 Richard2019-3",
  "schema:description": "labxctTAPP instance derived from Richard et al. 2019 (Chem. Geol.) Synthetic quartz (fluid incl.) ROI scan (high-res) Nikon XTH 320/225 U. Strathclyde (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:xRaySourceConfiguration = Microfocus multi-metal target (225 kV); ada:detectorType = Flat panel photodetector (2000 \u00d7 2000 px, cell size 0.2 \u00d7 0.2 mm); ada:beamHardeningCorrectionMethod = None (conditions did not saturate detector; not required).",
  "ada:targetMaterialTemplate": {
    "ada:targetMaterialDeclaration": "Synthetic quartz monocrystal with aqueous fluid inclusions",
    "ada:targetMaterialColumns": [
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
      }
    ],
    "ada:defaultTargetMaterials": []
  },
  "ada:targetFeature": "Fluid inclusion morphology and phase volumes",
  "schema:object": [
    {
      "schema:additionalType": [
        {
          "@id": "https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample"
        }
      ],
      "schema:additionalProperty": [
        {
          "@id": "ada:parameter/labxctTAPP/sampleDimensionsDefault",
          "@type": [
            "schema:PropertyValueSpecification"
          ],
          "schema:valueName": "sampleDimensionsDefault",
          "schema:name": "Sample Dimensions (L \u00d7 W \u00d7 H)",
          "ada:dataType": "string",
          "ada:fieldScope": "session",
          "schema:defaultValue": "3 \u00d7 5 \u00d7 2 cm"
        },
        {
          "@id": "ada:parameter/module/SamplingUnitSelection/preAnalysisImagingAndScreeningDefault",
          "@type": [
            "schema:PropertyValueSpecification"
          ],
          "schema:valueName": "preAnalysisImagingAndScreeningDefault",
          "schema:name": "Pre-Analysis Imaging and Screening",
          "ada:dataType": "string",
          "ada:fieldScope": "session",
          "schema:defaultValue": "Optical photography identifying the fluid inclusion array; inclusion #3 targeted for the high-resolution region-of-interest scan (Fig. 2)"
        }
      ],
      "@type": [
        "schema:Thing"
      ]
    }
  ],
  "ada:xRaySourceConfiguration": "Microfocus multi-metal target (225 kV)",
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/labxctTAPP/xRayTubeAnodeMaterial",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/xRayTubeAnodeMaterial"
        }
      ],
      "schema:name": "X-ray Tube Anode Material",
      "schema:value": "Silver (for Sample B)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/detectorArraySize",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/detectorArraySize"
        }
      ],
      "schema:name": "Detector Array Size",
      "schema:value": "2000 \u00d7 2000 pixels"
    },
    {
      "@id": "ada:parameter/labxctTAPP/detectorPixelSize",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/detectorPixelSize"
        }
      ],
      "schema:name": "Detector Pixel Size",
      "schema:value": 0.2,
      "schema:unitText": "no value available: unnamed property",
      "schema:description": "0.2 \u00d7 0.2 mm cell size"
    },
    {
      "@id": "ada:parameter/labxctTAPP/xRayPowerDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "xRayPowerDefault",
      "schema:name": "X-ray Power",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 7.4,
      "schema:description": "7.4 W"
    },
    {
      "@id": "ada:parameter/labxctTAPP/numberOfProjectionsDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "numberOfProjectionsDefault",
      "schema:name": "Number of Projections",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 3141
    },
    {
      "@id": "ada:parameter/labxctTAPP/exposureTimePerProjectionDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "exposureTimePerProjectionDefault",
      "schema:name": "Exposure Time per Projection",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 1.415,
      "schema:description": "1.415 s"
    },
    {
      "@id": "ada:parameter/labxctTAPP/framesAveragedPerProjectionDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "framesAveragedPerProjectionDefault",
      "schema:name": "Frames Averaged per Projection",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 1,
      "schema:description": "1 frame per projection"
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationMethodDefault",
      "schema:name": "Segmentation Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Manual grayscale threshold"
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationThresholdValuesOrCriteriaDefault",
      "schema:name": "Segmentation Threshold Values or Criteria",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Manual threshold: vapor = darker, liquid = brighter pixels; specific values N"
    },
    {
      "@id": "ada:parameter/labxctTAPP/phaseIdentificationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "phaseIdentificationMethodDefault",
      "schema:name": "Phase Identification Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Phase identified by grayscale contrast (vapor darker, liquid brighter)"
    }
  ],
  "ada:detectorType": "Flat panel photodetector (2000 \u00d7 2000 px, cell size 0.2 \u00d7 0.2 mm)",
  "schema:instrument": [
    {
      "ada:toolRole": "dataReduction",
      "schema:name": "Avizo 9.2.0",
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    },
    {
      "schema:additionalType": [
        "XCT",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "ada:acceleratingVoltageDefault": "160 kV",
      "ada:tubeCurrentDefault": "46 \u00b5A (Ag target)",
      "ada:xRayPreFilterDefault": "None (conditions did not require filtering)",
      "ada:voxelSizeDefault": "7.7 \u00b5m",
      "schema:manufacturer": {
        "schema:name": "Nikon",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Nikon XTH 320/225",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "@id": "ex:labxctTAPP-Richard2019-3/instrument/XCT"
    }
  ],
  "ada:samplingUnitSelectionCriteriaDefault": "1.4 x 1.4 x 1.4 mm region of interest containing fluid inclusion #3, scanned at higher resolution after the whole-sample scan",
  "ada:beamHardeningCorrectionMethod": "None (conditions did not saturate detector; not required)",
  "ada:reportedPropertyTemplate": {
    "ada:defaultReportedProperties": [
      "Total fluid inclusion volume (mm3)",
      "vapour volume (mm3)",
      "liquid volume (mm3)",
      "vapour volumetric fraction phi_vap (%)"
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
      "schema:termCode": "Lab XCT",
      "schema:name": "Lab XCT"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "U. Strathclyde, Glasgow, UK"
  },
  "ada:samplingUnitType": "Region of interest (individual fluid inclusion) > Phase (vapour, liquid)",
  "ada:analyticalMode": [
    "Single-volume"
  ],
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:description": "Bulk specimen or fragment (as received) \u2014 Sample B, a 3 \u00d7 5 \u00d7 2 cm synthetic quartz monocrystal: \"No sectioning was carried out prior to HRXCT scanning\" (p.2)",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 2
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Lab-XCT analytical workflow"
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
  "ada:applicableSampleDimensionRange": "no value available: ada:applicableSampleDimensionRange",
  "ada:minimumSubVolumeOverlap": -9999,
  "ada:outputDataFormatDefault": "missing",
  "ada:reconstructionAlgorithm": "missing",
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

ex:labxctTAPP-Richard2019-3 a schema1:Action,
        schema1:HowTo,
        prov:Plan,
        ada:TAPPDefinition,
        bios:LabProtocol ;
    schema1:actionProcess [ a schema1:HowTo ;
            schema1:name "Lab-XCT analytical workflow" ;
            schema1:step [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "Bulk specimen or fragment (as received) — Sample B, a 3 × 5 × 2 cm synthetic quartz monocrystal: \"No sectioning was carried out prior to HRXCT scanning\" (p.2)" ;
                    schema1:name "Sample preparation" ;
                    schema1:position 1 ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:name "Data processing" ;
                    schema1:position 2 ] ] ;
    schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorArraySize>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorPixelSize>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/exposureTimePerProjectionDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/framesAveragedPerProjectionDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/numberOfProjectionsDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/phaseIdentificationMethodDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationMethodDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayPowerDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayTubeAnodeMaterial> ;
    schema1:datePublished "no value available: schema:datePublished" ;
    schema1:description "labxctTAPP instance derived from Richard et al. 2019 (Chem. Geol.) Synthetic quartz (fluid incl.) ROI scan (high-res) Nikon XTH 320/225 U. Strathclyde (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:xRaySourceConfiguration = Microfocus multi-metal target (225 kV); ada:detectorType = Flat panel photodetector (2000 × 2000 px, cell size 0.2 × 0.2 mm); ada:beamHardeningCorrectionMethod = None (conditions did not saturate detector; not required)." ;
    schema1:instrument [ a schema1:SoftwareApplication ;
            schema1:additionalType <https://www.wikidata.org/entity/Q7397> ;
            schema1:name "Avizo 9.2.0" ;
            ada:toolRole "dataReduction" ],
        <https://example.org/labxctTAPP-Richard2019-3/instrument/XCT> ;
    schema1:location [ a schema1:Place ;
            schema1:name "U. Strathclyde, Glasgow, UK" ] ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:name "Lab XCT" ;
            schema1:termCode "Lab XCT" ] ;
    schema1:name "labxct protocol — Richard2019-3" ;
    schema1:object [ a schema1:Thing ;
            schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleDimensionsDefault>,
                <https://ada.astromat.org/metadata/parameter/module/SamplingUnitSelection/preAnalysisImagingAndScreeningDefault> ;
            schema1:additionalType <https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample> ] ;
    schema1:variableMeasured [ schema1:defaultValue "no value available: schema:defaultValue" ;
            schema1:name "Calibration Factor and Determination Method" ] ;
    ada:analyticalMode "Single-volume" ;
    ada:applicableSampleDimensionRange "no value available: ada:applicableSampleDimensionRange" ;
    ada:beamHardeningCorrectionMethod "None (conditions did not saturate detector; not required)" ;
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
    ada:detectorType "Flat panel photodetector (2000 × 2000 px, cell size 0.2 × 0.2 mm)" ;
    ada:minimumSubVolumeOverlap -9999 ;
    ada:outputDataFormatDefault "missing" ;
    ada:reconstructionAlgorithm "missing" ;
    ada:reportedPropertyTemplate [ ada:defaultReportedProperties "Total fluid inclusion volume (mm3)",
                "liquid volume (mm3)",
                "vapour volume (mm3)",
                "vapour volumetric fraction phi_vap (%)" ;
            ada:reportedPropertyColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "reportedProperty" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ] ;
    ada:samplingUnitSelectionCriteriaDefault "1.4 x 1.4 x 1.4 mm region of interest containing fluid inclusion #3, scanned at higher resolution after the whole-sample scan" ;
    ada:samplingUnitType "Region of interest (individual fluid inclusion) > Phase (vapour, liquid)" ;
    ada:targetFeature "Fluid inclusion morphology and phase volumes" ;
    ada:targetMaterialTemplate [ ada:targetMaterialColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "targetMaterial" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ;
            ada:targetMaterialDeclaration "Synthetic quartz monocrystal with aqueous fluid inclusions" ] ;
    ada:xRaySourceConfiguration "Microfocus multi-metal target (225 kV)" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/exposureTimePerProjectionDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 1.415e+00 ;
    schema1:description "1.415 s" ;
    schema1:name "Exposure Time per Projection" ;
    schema1:valueName "exposureTimePerProjectionDefault" ;
    ada:dataType "number" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/framesAveragedPerProjectionDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 1 ;
    schema1:description "1 frame per projection" ;
    schema1:name "Frames Averaged per Projection" ;
    schema1:valueName "framesAveragedPerProjectionDefault" ;
    ada:dataType "integer" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/numberOfProjectionsDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 3141 ;
    schema1:name "Number of Projections" ;
    schema1:valueName "numberOfProjectionsDefault" ;
    ada:dataType "integer" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/phaseIdentificationMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Phase identified by grayscale contrast (vapor darker, liquid brighter)" ;
    schema1:name "Phase Identification Method" ;
    schema1:valueName "phaseIdentificationMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleDimensionsDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "3 × 5 × 2 cm" ;
    schema1:name "Sample Dimensions (L × W × H)" ;
    schema1:valueName "sampleDimensionsDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Manual grayscale threshold" ;
    schema1:name "Segmentation Method" ;
    schema1:valueName "segmentationMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Manual threshold: vapor = darker, liquid = brighter pixels; specific values N" ;
    schema1:name "Segmentation Threshold Values or Criteria" ;
    schema1:valueName "segmentationThresholdValuesOrCriteriaDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayPowerDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 7.4e+00 ;
    schema1:description "7.4 W" ;
    schema1:name "X-ray Power" ;
    schema1:valueName "xRayPowerDefault" ;
    ada:dataType "number" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/module/SamplingUnitSelection/preAnalysisImagingAndScreeningDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Optical photography identifying the fluid inclusion array; inclusion #3 targeted for the high-resolution region-of-interest scan (Fig. 2)" ;
    schema1:name "Pre-Analysis Imaging and Screening" ;
    schema1:valueName "preAnalysisImagingAndScreeningDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://example.org/labxctTAPP-Richard2019-3/instrument/XCT> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "XCT" ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "Nikon" ] ;
    schema1:model [ a schema1:ProductModel ;
            schema1:name "Nikon XTH 320/225" ] ;
    schema1:name "no value available: schema:name" ;
    ada:acceleratingVoltageDefault "160 kV" ;
    ada:tubeCurrentDefault "46 µA (Ag target)" ;
    ada:voxelSizeDefault "7.7 µm" ;
    ada:xRayPreFilterDefault "None (conditions did not require filtering)" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorArraySize> a schema1:PropertyValue ;
    schema1:name "Detector Array Size" ;
    schema1:propertyID <https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorArraySize> ;
    schema1:value "2000 × 2000 pixels" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorPixelSize> a schema1:PropertyValue ;
    schema1:description "0.2 × 0.2 mm cell size" ;
    schema1:name "Detector Pixel Size" ;
    schema1:propertyID <https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorPixelSize> ;
    schema1:unitText "no value available: unnamed property" ;
    schema1:value 2e-01 .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayTubeAnodeMaterial> a schema1:PropertyValue ;
    schema1:name "X-ray Tube Anode Material" ;
    schema1:propertyID <https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayTubeAnodeMaterial> ;
    schema1:value "Silver (for Sample B)" .


```


### labxctTAPP example Richard2019-4
labxctTAPP instance derived from Richard et al. 2019 (Chem. Geol.) Fluid incl. minerals (C-I) Single-volume Phoenix Nanotom S U. Lorraine.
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
  "@id": "ex:labxctTAPP-Richard2019-4",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "labxct protocol — Richard2019-4",
  "schema:description": "labxctTAPP instance derived from Richard et al. 2019 (Chem. Geol.) Fluid incl. minerals (C-I) Single-volume Phoenix Nanotom S U. Lorraine (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:detectorType = CCD Hamamatsu (2300 × 2300 px); ada:beamHardeningCorrectionMethod = Software BHC applied per respective software.",
  "ada:targetMaterialTemplate": {
    "ada:targetMaterialDeclaration": "Minerals with fluid inclusions (quartz, garnet, emerald, wolframite, feldspar)",
    "ada:targetMaterialColumns": [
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
      }
    ],
    "ada:defaultTargetMaterials": []
  },
  "ada:targetFeature": "Fluid inclusion morphology and phase volumes",
  "schema:object": [
    {
      "schema:additionalType": [
        {
          "@id": "https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample"
        }
      ],
      "schema:additionalProperty": [
        {
          "@id": "ada:parameter/labxctTAPP/sampleDimensionsDefault",
          "@type": [
            "schema:PropertyValueSpecification"
          ],
          "schema:valueName": "sampleDimensionsDefault",
          "schema:name": "Sample Dimensions (L × W × H)",
          "ada:dataType": "string",
          "ada:fieldScope": "session",
          "schema:defaultValue": "Varies: 0.3×0.4 to 11×11×7 mm"
        },
        {
          "@id": "ada:parameter/module/SamplingUnitSelection/preAnalysisImagingAndScreeningDefault",
          "@type": [
            "schema:PropertyValueSpecification"
          ],
          "schema:valueName": "preAnalysisImagingAndScreeningDefault",
          "schema:name": "Pre-Analysis Imaging and Screening",
          "ada:dataType": "string",
          "ada:fieldScope": "session",
          "schema:defaultValue": "Optical microscopy under UV illumination, used to identify hydrocarbon-bearing phases within the inclusions (Fig. 9)"
        }
      ],
      "@type": [
        "schema:Thing"
      ]
    }
  ],
  "ada:detectorType": "CCD Hamamatsu (2300 × 2300 px)",
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/labxctTAPP/detectorArraySize",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/detectorArraySize"
        }
      ],
      "schema:name": "Detector Array Size",
      "schema:value": "2300 × 2300 pixels"
    },
    {
      "@id": "ada:parameter/labxctTAPP/sourceToObjectDistanceDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "sourceToObjectDistanceDefault",
      "schema:name": "Source-to-Object Distance (SOD)",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 6,
      "schema:description": "6–55 mm (varies by sample)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/numberOfProjectionsDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "numberOfProjectionsDefault",
      "schema:name": "Number of Projections",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 1200,
      "schema:description": "1200–2000 (varies by sample)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/exposureTimePerProjectionDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "exposureTimePerProjectionDefault",
      "schema:name": "Exposure Time per Projection",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 750,
      "schema:description": "750–1250 ms (varies by sample)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/framesAveragedPerProjectionDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "framesAveragedPerProjectionDefault",
      "schema:name": "Frames Averaged per Projection",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 3,
      "schema:description": "3–6 (varies by sample)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/ringArtifactCorrectionMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "ringArtifactCorrectionMethodDefault",
      "schema:name": "Ring Artifact Correction Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Software ring artifact correction filter applied during analysis"
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationMethodDefault",
      "schema:name": "Segmentation Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Manual grayscale threshold per phase"
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationThresholdValuesOrCriteriaDefault",
      "schema:name": "Segmentation Threshold Values or Criteria",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Manual threshold per phase; specific values N"
    },
    {
      "@id": "ada:parameter/labxctTAPP/phaseIdentificationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "phaseIdentificationMethodDefault",
      "schema:name": "Phase Identification Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Phases by grayscale contrast; minerals by differential attenuation"
    }
  ],
  "schema:instrument": [
    {
      "schema:additionalType": [
        "XCT",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "ada:acceleratingVoltageDefault": "90–115 kV (varies by sample)",
      "ada:tubeCurrentDefault": "65–115 µA (varies by sample)",
      "ada:voxelSizeDefault": "0.77–3.5 µm (varies by sample)",
      "schema:manufacturer": {
        "schema:name": "GE / Waygate",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Phoenix Nanotom S",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "ada:xRayPreFilterDefault": "no value available: ada:xRayPreFilterDefault",
      "@id": "ex:labxctTAPP-Richard2019-4/instrument/XCT"
    },
    {
      "ada:toolRole": "dataReduction",
      "schema:name": "Avizo 9.2.0",
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    }
  ],
  "ada:beamHardeningCorrectionMethod": "Software BHC applied per respective software",
  "ada:reportedPropertyTemplate": {
    "ada:defaultReportedProperties": [
      "Total fluid inclusion volume (mm3)",
      "phase volumes (mm3)",
      "vapour volumetric fraction phi_vap (%)"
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
      "schema:termCode": "Lab XCT (nano-CT)",
      "schema:name": "Lab XCT (nano-CT)"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "Université de Lorraine, France"
  },
  "schema:relatedLink": [
    {
      "schema:linkRelationship": "coupledTechnique",
      "schema:target": {
        "schema:name": "Confocal laser scanning microscopy (Sample I)",
        "schema:description": "CLSM performed on same inclusion for volumetric cross-validation"
      },
      "@type": [
        "schema:CreativeWork"
      ],
      "schema:url": "http://www.opengis.net/def/nil/OGC/0/missing"
    }
  ],
  "ada:samplingUnitType": "Region of interest (individual fluid inclusion) > Phase (vapour, liquid, oil, solid bitumen)",
  "ada:analyticalMode": [
    "Single-volume"
  ],
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:description": "Polished section or chip; Bulk specimen or fragment (as received) — varies by sample. C: quartz lamella \"doubly polished to reach a 0.4 mm thickness for optical microscopy and HRXCT analyses\" (p.2). D, E: \"No sectioning was carried out prior to HRXCT scanning\", each scanned entirely (p.6). F: \"a chip (3×4×0.2 mm) of a doubly polished thick section\" (p.6). G, H: \"chips (5×5×0.5 mm) of doubly polished thick sections\" (p.6). I: \"a chip (3×4×0.15 mm) of a doubly polished thick section\" (p.7)",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 2
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Lab-XCT analytical workflow"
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
  "ada:applicableSampleDimensionRange": "no value available: ada:applicableSampleDimensionRange",
  "ada:minimumSubVolumeOverlap": -9999,
  "ada:outputDataFormatDefault": "missing",
  "ada:reconstructionAlgorithm": "missing",
  "ada:samplingUnitSelectionCriteriaDefault": "no value available: ada:samplingUnitSelectionCriteriaDefault",
  "ada:xRaySourceConfiguration": "missing",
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
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/XCT/tapp/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ada": "https://ada.astromat.org/metadata/",
      "ex": "https://example.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "prov": "http://www.w3.org/ns/prov#"
    }
  ],
  "@id": "ex:labxctTAPP-Richard2019-4",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "labxct protocol \u2014 Richard2019-4",
  "schema:description": "labxctTAPP instance derived from Richard et al. 2019 (Chem. Geol.) Fluid incl. minerals (C-I) Single-volume Phoenix Nanotom S U. Lorraine (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:detectorType = CCD Hamamatsu (2300 \u00d7 2300 px); ada:beamHardeningCorrectionMethod = Software BHC applied per respective software.",
  "ada:targetMaterialTemplate": {
    "ada:targetMaterialDeclaration": "Minerals with fluid inclusions (quartz, garnet, emerald, wolframite, feldspar)",
    "ada:targetMaterialColumns": [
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
      }
    ],
    "ada:defaultTargetMaterials": []
  },
  "ada:targetFeature": "Fluid inclusion morphology and phase volumes",
  "schema:object": [
    {
      "schema:additionalType": [
        {
          "@id": "https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample"
        }
      ],
      "schema:additionalProperty": [
        {
          "@id": "ada:parameter/labxctTAPP/sampleDimensionsDefault",
          "@type": [
            "schema:PropertyValueSpecification"
          ],
          "schema:valueName": "sampleDimensionsDefault",
          "schema:name": "Sample Dimensions (L \u00d7 W \u00d7 H)",
          "ada:dataType": "string",
          "ada:fieldScope": "session",
          "schema:defaultValue": "Varies: 0.3\u00d70.4 to 11\u00d711\u00d77 mm"
        },
        {
          "@id": "ada:parameter/module/SamplingUnitSelection/preAnalysisImagingAndScreeningDefault",
          "@type": [
            "schema:PropertyValueSpecification"
          ],
          "schema:valueName": "preAnalysisImagingAndScreeningDefault",
          "schema:name": "Pre-Analysis Imaging and Screening",
          "ada:dataType": "string",
          "ada:fieldScope": "session",
          "schema:defaultValue": "Optical microscopy under UV illumination, used to identify hydrocarbon-bearing phases within the inclusions (Fig. 9)"
        }
      ],
      "@type": [
        "schema:Thing"
      ]
    }
  ],
  "ada:detectorType": "CCD Hamamatsu (2300 \u00d7 2300 px)",
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/labxctTAPP/detectorArraySize",
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "ada:parameter/labxctTAPP/detectorArraySize"
        }
      ],
      "schema:name": "Detector Array Size",
      "schema:value": "2300 \u00d7 2300 pixels"
    },
    {
      "@id": "ada:parameter/labxctTAPP/sourceToObjectDistanceDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "sourceToObjectDistanceDefault",
      "schema:name": "Source-to-Object Distance (SOD)",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 6,
      "schema:description": "6\u201355 mm (varies by sample)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/numberOfProjectionsDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "numberOfProjectionsDefault",
      "schema:name": "Number of Projections",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 1200,
      "schema:description": "1200\u20132000 (varies by sample)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/exposureTimePerProjectionDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "exposureTimePerProjectionDefault",
      "schema:name": "Exposure Time per Projection",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 750,
      "schema:description": "750\u20131250 ms (varies by sample)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/framesAveragedPerProjectionDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "framesAveragedPerProjectionDefault",
      "schema:name": "Frames Averaged per Projection",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 3,
      "schema:description": "3\u20136 (varies by sample)"
    },
    {
      "@id": "ada:parameter/labxctTAPP/ringArtifactCorrectionMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "ringArtifactCorrectionMethodDefault",
      "schema:name": "Ring Artifact Correction Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Software ring artifact correction filter applied during analysis"
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationMethodDefault",
      "schema:name": "Segmentation Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Manual grayscale threshold per phase"
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationThresholdValuesOrCriteriaDefault",
      "schema:name": "Segmentation Threshold Values or Criteria",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Manual threshold per phase; specific values N"
    },
    {
      "@id": "ada:parameter/labxctTAPP/phaseIdentificationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "phaseIdentificationMethodDefault",
      "schema:name": "Phase Identification Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Phases by grayscale contrast; minerals by differential attenuation"
    }
  ],
  "schema:instrument": [
    {
      "schema:additionalType": [
        "XCT",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "ada:acceleratingVoltageDefault": "90\u2013115 kV (varies by sample)",
      "ada:tubeCurrentDefault": "65\u2013115 \u00b5A (varies by sample)",
      "ada:voxelSizeDefault": "0.77\u20133.5 \u00b5m (varies by sample)",
      "schema:manufacturer": {
        "schema:name": "GE / Waygate",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Phoenix Nanotom S",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "ada:xRayPreFilterDefault": "no value available: ada:xRayPreFilterDefault",
      "@id": "ex:labxctTAPP-Richard2019-4/instrument/XCT"
    },
    {
      "ada:toolRole": "dataReduction",
      "schema:name": "Avizo 9.2.0",
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    }
  ],
  "ada:beamHardeningCorrectionMethod": "Software BHC applied per respective software",
  "ada:reportedPropertyTemplate": {
    "ada:defaultReportedProperties": [
      "Total fluid inclusion volume (mm3)",
      "phase volumes (mm3)",
      "vapour volumetric fraction phi_vap (%)"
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
      "schema:termCode": "Lab XCT (nano-CT)",
      "schema:name": "Lab XCT (nano-CT)"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "Universit\u00e9 de Lorraine, France"
  },
  "schema:relatedLink": [
    {
      "schema:linkRelationship": "coupledTechnique",
      "schema:target": {
        "schema:name": "Confocal laser scanning microscopy (Sample I)",
        "schema:description": "CLSM performed on same inclusion for volumetric cross-validation"
      },
      "@type": [
        "schema:CreativeWork"
      ],
      "schema:url": "http://www.opengis.net/def/nil/OGC/0/missing"
    }
  ],
  "ada:samplingUnitType": "Region of interest (individual fluid inclusion) > Phase (vapour, liquid, oil, solid bitumen)",
  "ada:analyticalMode": [
    "Single-volume"
  ],
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:description": "Polished section or chip; Bulk specimen or fragment (as received) \u2014 varies by sample. C: quartz lamella \"doubly polished to reach a 0.4 mm thickness for optical microscopy and HRXCT analyses\" (p.2). D, E: \"No sectioning was carried out prior to HRXCT scanning\", each scanned entirely (p.6). F: \"a chip (3\u00d74\u00d70.2 mm) of a doubly polished thick section\" (p.6). G, H: \"chips (5\u00d75\u00d70.5 mm) of doubly polished thick sections\" (p.6). I: \"a chip (3\u00d74\u00d70.15 mm) of a doubly polished thick section\" (p.7)",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 2
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Lab-XCT analytical workflow"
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
  "ada:applicableSampleDimensionRange": "no value available: ada:applicableSampleDimensionRange",
  "ada:minimumSubVolumeOverlap": -9999,
  "ada:outputDataFormatDefault": "missing",
  "ada:reconstructionAlgorithm": "missing",
  "ada:samplingUnitSelectionCriteriaDefault": "no value available: ada:samplingUnitSelectionCriteriaDefault",
  "ada:xRaySourceConfiguration": "missing",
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

ex:labxctTAPP-Richard2019-4 a schema1:Action,
        schema1:HowTo,
        prov:Plan,
        ada:TAPPDefinition,
        bios:LabProtocol ;
    schema1:actionProcess [ a schema1:HowTo ;
            schema1:name "Lab-XCT analytical workflow" ;
            schema1:step [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "Polished section or chip; Bulk specimen or fragment (as received) — varies by sample. C: quartz lamella \"doubly polished to reach a 0.4 mm thickness for optical microscopy and HRXCT analyses\" (p.2). D, E: \"No sectioning was carried out prior to HRXCT scanning\", each scanned entirely (p.6). F: \"a chip (3×4×0.2 mm) of a doubly polished thick section\" (p.6). G, H: \"chips (5×5×0.5 mm) of doubly polished thick sections\" (p.6). I: \"a chip (3×4×0.15 mm) of a doubly polished thick section\" (p.7)" ;
                    schema1:name "Sample preparation" ;
                    schema1:position 1 ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:name "Data processing" ;
                    schema1:position 2 ] ] ;
    schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorArraySize>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/exposureTimePerProjectionDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/framesAveragedPerProjectionDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/numberOfProjectionsDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/phaseIdentificationMethodDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/ringArtifactCorrectionMethodDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationMethodDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/sourceToObjectDistanceDefault> ;
    schema1:datePublished "no value available: schema:datePublished" ;
    schema1:description "labxctTAPP instance derived from Richard et al. 2019 (Chem. Geol.) Fluid incl. minerals (C-I) Single-volume Phoenix Nanotom S U. Lorraine (publication column of Lab-XCT_TAPP_v50.csv). Reported detail: ada:detectorType = CCD Hamamatsu (2300 × 2300 px); ada:beamHardeningCorrectionMethod = Software BHC applied per respective software." ;
    schema1:instrument [ a schema1:SoftwareApplication ;
            schema1:additionalType <https://www.wikidata.org/entity/Q7397> ;
            schema1:name "Avizo 9.2.0" ;
            ada:toolRole "dataReduction" ],
        <https://example.org/labxctTAPP-Richard2019-4/instrument/XCT> ;
    schema1:location [ a schema1:Place ;
            schema1:name "Université de Lorraine, France" ] ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:name "Lab XCT (nano-CT)" ;
            schema1:termCode "Lab XCT (nano-CT)" ] ;
    schema1:name "labxct protocol — Richard2019-4" ;
    schema1:object [ a schema1:Thing ;
            schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleDimensionsDefault>,
                <https://ada.astromat.org/metadata/parameter/module/SamplingUnitSelection/preAnalysisImagingAndScreeningDefault> ;
            schema1:additionalType <https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample> ] ;
    schema1:relatedLink [ a schema1:CreativeWork ;
            schema1:linkRelationship "coupledTechnique" ;
            schema1:target [ schema1:description "CLSM performed on same inclusion for volumetric cross-validation" ;
                    schema1:name "Confocal laser scanning microscopy (Sample I)" ] ;
            schema1:url "http://www.opengis.net/def/nil/OGC/0/missing" ] ;
    schema1:variableMeasured [ schema1:defaultValue "no value available: schema:defaultValue" ;
            schema1:name "Calibration Factor and Determination Method" ] ;
    ada:analyticalMode "Single-volume" ;
    ada:applicableSampleDimensionRange "no value available: ada:applicableSampleDimensionRange" ;
    ada:beamHardeningCorrectionMethod "Software BHC applied per respective software" ;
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
    ada:detectorType "CCD Hamamatsu (2300 × 2300 px)" ;
    ada:minimumSubVolumeOverlap -9999 ;
    ada:outputDataFormatDefault "missing" ;
    ada:reconstructionAlgorithm "missing" ;
    ada:reportedPropertyTemplate [ ada:defaultReportedProperties "Total fluid inclusion volume (mm3)",
                "phase volumes (mm3)",
                "vapour volumetric fraction phi_vap (%)" ;
            ada:reportedPropertyColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "reportedProperty" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ] ;
    ada:samplingUnitSelectionCriteriaDefault "no value available: ada:samplingUnitSelectionCriteriaDefault" ;
    ada:samplingUnitType "Region of interest (individual fluid inclusion) > Phase (vapour, liquid, oil, solid bitumen)" ;
    ada:targetFeature "Fluid inclusion morphology and phase volumes" ;
    ada:targetMaterialTemplate [ ada:targetMaterialColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "targetMaterial" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ;
            ada:targetMaterialDeclaration "Minerals with fluid inclusions (quartz, garnet, emerald, wolframite, feldspar)" ] ;
    ada:xRaySourceConfiguration "missing" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/exposureTimePerProjectionDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 750 ;
    schema1:description "750–1250 ms (varies by sample)" ;
    schema1:name "Exposure Time per Projection" ;
    schema1:valueName "exposureTimePerProjectionDefault" ;
    ada:dataType "number" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/framesAveragedPerProjectionDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 3 ;
    schema1:description "3–6 (varies by sample)" ;
    schema1:name "Frames Averaged per Projection" ;
    schema1:valueName "framesAveragedPerProjectionDefault" ;
    ada:dataType "integer" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/numberOfProjectionsDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 1200 ;
    schema1:description "1200–2000 (varies by sample)" ;
    schema1:name "Number of Projections" ;
    schema1:valueName "numberOfProjectionsDefault" ;
    ada:dataType "integer" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/phaseIdentificationMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Phases by grayscale contrast; minerals by differential attenuation" ;
    schema1:name "Phase Identification Method" ;
    schema1:valueName "phaseIdentificationMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/ringArtifactCorrectionMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Software ring artifact correction filter applied during analysis" ;
    schema1:name "Ring Artifact Correction Method" ;
    schema1:valueName "ringArtifactCorrectionMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleDimensionsDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Varies: 0.3×0.4 to 11×11×7 mm" ;
    schema1:name "Sample Dimensions (L × W × H)" ;
    schema1:valueName "sampleDimensionsDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Manual grayscale threshold per phase" ;
    schema1:name "Segmentation Method" ;
    schema1:valueName "segmentationMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Manual threshold per phase; specific values N" ;
    schema1:name "Segmentation Threshold Values or Criteria" ;
    schema1:valueName "segmentationThresholdValuesOrCriteriaDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/sourceToObjectDistanceDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 6 ;
    schema1:description "6–55 mm (varies by sample)" ;
    schema1:name "Source-to-Object Distance (SOD)" ;
    schema1:valueName "sourceToObjectDistanceDefault" ;
    ada:dataType "number" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/module/SamplingUnitSelection/preAnalysisImagingAndScreeningDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Optical microscopy under UV illumination, used to identify hydrocarbon-bearing phases within the inclusions (Fig. 9)" ;
    schema1:name "Pre-Analysis Imaging and Screening" ;
    schema1:valueName "preAnalysisImagingAndScreeningDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://example.org/labxctTAPP-Richard2019-4/instrument/XCT> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "XCT" ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "GE / Waygate" ] ;
    schema1:model [ a schema1:ProductModel ;
            schema1:name "Phoenix Nanotom S" ] ;
    schema1:name "no value available: schema:name" ;
    ada:acceleratingVoltageDefault "90–115 kV (varies by sample)" ;
    ada:tubeCurrentDefault "65–115 µA (varies by sample)" ;
    ada:voxelSizeDefault "0.77–3.5 µm (varies by sample)" ;
    ada:xRayPreFilterDefault "no value available: ada:xRayPreFilterDefault" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorArraySize> a schema1:PropertyValue ;
    schema1:name "Detector Array Size" ;
    schema1:propertyID <https://ada.astromat.org/metadata/parameter/labxctTAPP/detectorArraySize> ;
    schema1:value "2300 × 2300 pixels" .


```


### labxctTAPP example Tait2014
labxctTAPP instance derived from Tait 2014 (Thesis) Watson 012 H7 chondrite Single-volume XRADIA XRM500 CSIRO Kensington.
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
  "@id": "ex:labxctTAPP-Tait2014",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "labxct protocol — Tait2014",
  "schema:description": "labxctTAPP instance derived from Tait 2014 (Thesis) Watson 012 H7 chondrite Single-volume XRADIA XRM500 CSIRO Kensington (publication column of Lab-XCT_TAPP_v50.csv).",
  "ada:targetMaterialTemplate": {
    "ada:targetMaterialDeclaration": "H7 ordinary chondrite (Watson 012)",
    "ada:targetMaterialColumns": [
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
      }
    ],
    "ada:defaultTargetMaterials": []
  },
  "ada:targetFeature": "Plagioclase network connectivity; partial melt evidence",
  "schema:object": [
    {
      "schema:additionalType": [
        {
          "@id": "https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample"
        }
      ],
      "schema:additionalProperty": [
        {
          "@id": "ada:parameter/labxctTAPP/sampleDimensionsDefault",
          "@type": [
            "schema:PropertyValueSpecification"
          ],
          "schema:valueName": "sampleDimensionsDefault",
          "schema:name": "Sample Dimensions (L × W × H)",
          "ada:dataType": "string",
          "ada:fieldScope": "session",
          "schema:defaultValue": "8 mm diameter core"
        }
      ],
      "@type": [
        "schema:Thing"
      ]
    }
  ],
  "schema:instrument": [
    {
      "schema:additionalType": [
        "XCT",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "ada:acceleratingVoltageDefault": "70 kV",
      "ada:tubeCurrentDefault": "86 µA",
      "ada:voxelSizeDefault": "1.923 µm",
      "schema:manufacturer": {
        "schema:name": "Zeiss",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "XRADIA XRM500",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "ada:xRayPreFilterDefault": "no value available: ada:xRayPreFilterDefault",
      "@id": "ex:labxctTAPP-Tait2014/instrument/XCT"
    },
    {
      "ada:toolRole": "dataReduction",
      "schema:name": "AvizoFire 8.0; Matlab; Drishti 2.0",
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    }
  ],
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/labxctTAPP/xRayPowerDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "xRayPowerDefault",
      "schema:name": "X-ray Power",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 7,
      "schema:description": "7 W"
    },
    {
      "@id": "ada:parameter/labxctTAPP/rotationRangeDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "rotationRangeDefault",
      "schema:name": "Rotation Range",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 360,
      "schema:description": "360°"
    },
    {
      "@id": "ada:parameter/labxctTAPP/numberOfProjectionsDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "numberOfProjectionsDefault",
      "schema:name": "Number of Projections",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 2000
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationMethodDefault",
      "schema:name": "Segmentation Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Dedicated workflow (Godel 2013) modified for plagioclase network segmentation"
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationThresholdValuesOrCriteriaDefault",
      "schema:name": "Segmentation Threshold Values or Criteria",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Dedicated workflow; specific threshold values N"
    },
    {
      "@id": "ada:parameter/labxctTAPP/phaseIdentificationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "phaseIdentificationMethodDefault",
      "schema:name": "Phase Identification Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Plagioclase targeted; olivine + pyroxene not separately resolved; troilite/oxyhydroxide indistinguishable"
    }
  ],
  "ada:reportedPropertyTemplate": {
    "ada:defaultReportedProperties": [
      "Plagioclase network interconnectivity"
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
      "schema:termCode": "Lab XCT (nano-CT)",
      "schema:name": "Lab XCT (nano-CT)"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "CSIRO, Kensington, Western Australia"
  },
  "schema:relatedLink": [
    {
      "schema:linkRelationship": "coupledTechnique",
      "schema:target": {
        "schema:name": "Optical microscopy; EBSD",
        "schema:description": "XCT qualitatively compared with thin sections and EBSD"
      },
      "@type": [
        "schema:CreativeWork"
      ],
      "schema:url": "http://www.opengis.net/def/nil/OGC/0/missing"
    }
  ],
  "ada:samplingUnitType": "Whole sample (8 mm core) > Phase (plagioclase network)",
  "ada:analyticalMode": [
    "Single-volume"
  ],
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:description": "Core or trimmed billet — \"An 8 mm diameter core was drilled from the Watson 012 sample and then scanned\" (p.9)",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 2
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Lab-XCT analytical workflow"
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
  "ada:applicableSampleDimensionRange": "no value available: ada:applicableSampleDimensionRange",
  "ada:beamHardeningCorrectionMethod": "missing",
  "ada:detectorType": "missing",
  "ada:minimumSubVolumeOverlap": -9999,
  "ada:outputDataFormatDefault": "missing",
  "ada:reconstructionAlgorithm": "missing",
  "ada:samplingUnitSelectionCriteriaDefault": "no value available: ada:samplingUnitSelectionCriteriaDefault",
  "ada:xRaySourceConfiguration": "missing",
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
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/XCT/tapp/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ada": "https://ada.astromat.org/metadata/",
      "ex": "https://example.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "prov": "http://www.w3.org/ns/prov#"
    }
  ],
  "@id": "ex:labxctTAPP-Tait2014",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "labxct protocol \u2014 Tait2014",
  "schema:description": "labxctTAPP instance derived from Tait 2014 (Thesis) Watson 012 H7 chondrite Single-volume XRADIA XRM500 CSIRO Kensington (publication column of Lab-XCT_TAPP_v50.csv).",
  "ada:targetMaterialTemplate": {
    "ada:targetMaterialDeclaration": "H7 ordinary chondrite (Watson 012)",
    "ada:targetMaterialColumns": [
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
      }
    ],
    "ada:defaultTargetMaterials": []
  },
  "ada:targetFeature": "Plagioclase network connectivity; partial melt evidence",
  "schema:object": [
    {
      "schema:additionalType": [
        {
          "@id": "https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample"
        }
      ],
      "schema:additionalProperty": [
        {
          "@id": "ada:parameter/labxctTAPP/sampleDimensionsDefault",
          "@type": [
            "schema:PropertyValueSpecification"
          ],
          "schema:valueName": "sampleDimensionsDefault",
          "schema:name": "Sample Dimensions (L \u00d7 W \u00d7 H)",
          "ada:dataType": "string",
          "ada:fieldScope": "session",
          "schema:defaultValue": "8 mm diameter core"
        }
      ],
      "@type": [
        "schema:Thing"
      ]
    }
  ],
  "schema:instrument": [
    {
      "schema:additionalType": [
        "XCT",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "ada:acceleratingVoltageDefault": "70 kV",
      "ada:tubeCurrentDefault": "86 \u00b5A",
      "ada:voxelSizeDefault": "1.923 \u00b5m",
      "schema:manufacturer": {
        "schema:name": "Zeiss",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "XRADIA XRM500",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "ada:xRayPreFilterDefault": "no value available: ada:xRayPreFilterDefault",
      "@id": "ex:labxctTAPP-Tait2014/instrument/XCT"
    },
    {
      "ada:toolRole": "dataReduction",
      "schema:name": "AvizoFire 8.0; Matlab; Drishti 2.0",
      "@type": [
        "schema:SoftwareApplication"
      ],
      "schema:additionalType": [
        {
          "@id": "https://www.wikidata.org/entity/Q7397"
        }
      ]
    }
  ],
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/labxctTAPP/xRayPowerDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "xRayPowerDefault",
      "schema:name": "X-ray Power",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 7,
      "schema:description": "7 W"
    },
    {
      "@id": "ada:parameter/labxctTAPP/rotationRangeDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "rotationRangeDefault",
      "schema:name": "Rotation Range",
      "ada:dataType": "number",
      "ada:fieldScope": "session",
      "schema:defaultValue": 360,
      "schema:description": "360\u00b0"
    },
    {
      "@id": "ada:parameter/labxctTAPP/numberOfProjectionsDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "numberOfProjectionsDefault",
      "schema:name": "Number of Projections",
      "ada:dataType": "integer",
      "ada:fieldScope": "session",
      "schema:defaultValue": 2000
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationMethodDefault",
      "schema:name": "Segmentation Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Dedicated workflow (Godel 2013) modified for plagioclase network segmentation"
    },
    {
      "@id": "ada:parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationThresholdValuesOrCriteriaDefault",
      "schema:name": "Segmentation Threshold Values or Criteria",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Dedicated workflow; specific threshold values N"
    },
    {
      "@id": "ada:parameter/labxctTAPP/phaseIdentificationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "phaseIdentificationMethodDefault",
      "schema:name": "Phase Identification Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Plagioclase targeted; olivine + pyroxene not separately resolved; troilite/oxyhydroxide indistinguishable"
    }
  ],
  "ada:reportedPropertyTemplate": {
    "ada:defaultReportedProperties": [
      "Plagioclase network interconnectivity"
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
      "schema:termCode": "Lab XCT (nano-CT)",
      "schema:name": "Lab XCT (nano-CT)"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "CSIRO, Kensington, Western Australia"
  },
  "schema:relatedLink": [
    {
      "schema:linkRelationship": "coupledTechnique",
      "schema:target": {
        "schema:name": "Optical microscopy; EBSD",
        "schema:description": "XCT qualitatively compared with thin sections and EBSD"
      },
      "@type": [
        "schema:CreativeWork"
      ],
      "schema:url": "http://www.opengis.net/def/nil/OGC/0/missing"
    }
  ],
  "ada:samplingUnitType": "Whole sample (8 mm core) > Phase (plagioclase network)",
  "ada:analyticalMode": [
    "Single-volume"
  ],
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:description": "Core or trimmed billet \u2014 \"An 8 mm diameter core was drilled from the Watson 012 sample and then scanned\" (p.9)",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Data processing",
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 2
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "Lab-XCT analytical workflow"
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
  "ada:applicableSampleDimensionRange": "no value available: ada:applicableSampleDimensionRange",
  "ada:beamHardeningCorrectionMethod": "missing",
  "ada:detectorType": "missing",
  "ada:minimumSubVolumeOverlap": -9999,
  "ada:outputDataFormatDefault": "missing",
  "ada:reconstructionAlgorithm": "missing",
  "ada:samplingUnitSelectionCriteriaDefault": "no value available: ada:samplingUnitSelectionCriteriaDefault",
  "ada:xRaySourceConfiguration": "missing",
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

ex:labxctTAPP-Tait2014 a schema1:Action,
        schema1:HowTo,
        prov:Plan,
        ada:TAPPDefinition,
        bios:LabProtocol ;
    schema1:actionProcess [ a schema1:HowTo ;
            schema1:name "Lab-XCT analytical workflow" ;
            schema1:step [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "Core or trimmed billet — \"An 8 mm diameter core was drilled from the Watson 012 sample and then scanned\" (p.9)" ;
                    schema1:name "Sample preparation" ;
                    schema1:position 1 ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:name "Data processing" ;
                    schema1:position 2 ] ] ;
    schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/labxctTAPP/numberOfProjectionsDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/phaseIdentificationMethodDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/rotationRangeDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationMethodDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault>,
        <https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayPowerDefault> ;
    schema1:datePublished "no value available: schema:datePublished" ;
    schema1:description "labxctTAPP instance derived from Tait 2014 (Thesis) Watson 012 H7 chondrite Single-volume XRADIA XRM500 CSIRO Kensington (publication column of Lab-XCT_TAPP_v50.csv)." ;
    schema1:instrument [ a schema1:SoftwareApplication ;
            schema1:additionalType <https://www.wikidata.org/entity/Q7397> ;
            schema1:name "AvizoFire 8.0; Matlab; Drishti 2.0" ;
            ada:toolRole "dataReduction" ],
        <https://example.org/labxctTAPP-Tait2014/instrument/XCT> ;
    schema1:location [ a schema1:Place ;
            schema1:name "CSIRO, Kensington, Western Australia" ] ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:name "Lab XCT (nano-CT)" ;
            schema1:termCode "Lab XCT (nano-CT)" ] ;
    schema1:name "labxct protocol — Tait2014" ;
    schema1:object [ a schema1:Thing ;
            schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleDimensionsDefault> ;
            schema1:additionalType <https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample> ] ;
    schema1:relatedLink [ a schema1:CreativeWork ;
            schema1:linkRelationship "coupledTechnique" ;
            schema1:target [ schema1:description "XCT qualitatively compared with thin sections and EBSD" ;
                    schema1:name "Optical microscopy; EBSD" ] ;
            schema1:url "http://www.opengis.net/def/nil/OGC/0/missing" ] ;
    schema1:variableMeasured [ schema1:defaultValue "no value available: schema:defaultValue" ;
            schema1:name "Calibration Factor and Determination Method" ] ;
    ada:analyticalMode "Single-volume" ;
    ada:applicableSampleDimensionRange "no value available: ada:applicableSampleDimensionRange" ;
    ada:beamHardeningCorrectionMethod "missing" ;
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
    ada:detectorType "missing" ;
    ada:minimumSubVolumeOverlap -9999 ;
    ada:outputDataFormatDefault "missing" ;
    ada:reconstructionAlgorithm "missing" ;
    ada:reportedPropertyTemplate [ ada:defaultReportedProperties "Plagioclase network interconnectivity" ;
            ada:reportedPropertyColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "reportedProperty" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ] ;
    ada:samplingUnitSelectionCriteriaDefault "no value available: ada:samplingUnitSelectionCriteriaDefault" ;
    ada:samplingUnitType "Whole sample (8 mm core) > Phase (plagioclase network)" ;
    ada:targetFeature "Plagioclase network connectivity; partial melt evidence" ;
    ada:targetMaterialTemplate [ ada:targetMaterialColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "targetMaterial" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ;
            ada:targetMaterialDeclaration "H7 ordinary chondrite (Watson 012)" ] ;
    ada:xRaySourceConfiguration "missing" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/numberOfProjectionsDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 2000 ;
    schema1:name "Number of Projections" ;
    schema1:valueName "numberOfProjectionsDefault" ;
    ada:dataType "integer" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/phaseIdentificationMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Plagioclase targeted; olivine + pyroxene not separately resolved; troilite/oxyhydroxide indistinguishable" ;
    schema1:name "Phase Identification Method" ;
    schema1:valueName "phaseIdentificationMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/rotationRangeDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 360 ;
    schema1:description "360°" ;
    schema1:name "Rotation Range" ;
    schema1:valueName "rotationRangeDefault" ;
    ada:dataType "number" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/sampleDimensionsDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "8 mm diameter core" ;
    schema1:name "Sample Dimensions (L × W × H)" ;
    schema1:valueName "sampleDimensionsDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Dedicated workflow (Godel 2013) modified for plagioclase network segmentation" ;
    schema1:name "Segmentation Method" ;
    schema1:valueName "segmentationMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Dedicated workflow; specific threshold values N" ;
    schema1:name "Segmentation Threshold Values or Criteria" ;
    schema1:valueName "segmentationThresholdValuesOrCriteriaDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/labxctTAPP/xRayPowerDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 7 ;
    schema1:description "7 W" ;
    schema1:name "X-ray Power" ;
    schema1:valueName "xRayPowerDefault" ;
    ada:dataType "number" ;
    ada:fieldScope "session" .

<https://example.org/labxctTAPP-Tait2014/instrument/XCT> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "XCT" ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "Zeiss" ] ;
    schema1:model [ a schema1:ProductModel ;
            schema1:name "XRADIA XRM500" ] ;
    schema1:name "no value available: schema:name" ;
    ada:acceleratingVoltageDefault "70 kV" ;
    ada:tubeCurrentDefault "86 µA" ;
    ada:voxelSizeDefault "1.923 µm" ;
    ada:xRayPreFilterDefault "no value available: ada:xRayPreFilterDefault" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: Lab-XCT Technique-Aligned Protocol Profile (labxctTAPP)
description: 'Laboratory X-ray computed tomography (polychromatic cone-beam) extension
  of the base TAPP definition. Basic protocol-tier fields are required top-level ada:
  properties; Advanced protocol-tier fields are schema:additionalProperty[] PropertyValueSpecification
  entries. XCT has no per-element analyte axis, so no ada:targetSpeciesTemplate is
  defined. Generated from tapp/Current TAPPs/Lab-XCT_TAPP_v50.csv by tools/build_tapp.py.'
allOf:
- $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/tappDefinition/schema.yaml
- $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/modules/core/schema.yaml#/$defs/ProcedureIdentification
- $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/modules/samplingUnitSelection/schema.yaml#/$defs/ProcedureIdentification
- $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/modules/calibrationFactor/schema.yaml#/$defs/ProcedureIdentification
- type: object
  properties:
    ada:targetMaterialTemplate:
      type: object
      properties:
        ada:defaultTargetMaterials:
          type: array
          items:
            anyOf:
            - type: string
            - $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/tappDefinition/schema.yaml#/$defs/DefinedTerm
            - type: object
          title: Default Target Materials
      required:
      - ada:defaultTargetMaterials
      title: Target Material Template
    ada:targetFeature:
      description: The 3D internal features or properties the procedure is designed
        to characterize.
      type: string
      readOnly: true
    ada:applicableSampleDimensionRange:
      description: "The range of sample sizes compatible with this procedure at the
        target voxel size and geometric configuration. The upper bound is a hard constraint
        set by the instrument field of view (FOV) at the procedure's target magnification:
        FOV \u2248 detector array width \xD7 pixel size / geometric magnification
        (divide additionally by optical objective multiplier for Versa-class systems
        using optical magnification). For Mode A (single-volume): all three sample
        dimensions must fall within the FOV. For Mode B (multi-volume stitching):
        sample diameter must fall within the FOV; sample length along the rotation
        axis is effectively unlimited through stitching. The lower bound is a practical
        guideline: ~10 voxels across the smallest dimension."
      type: string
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
                  anyOf:
                  - title: "Sample Dimensions (L \xD7 W \xD7 H)"
                    description: "Physical dimensions of the sample in mm, reported
                      as length \xD7 width \xD7 height (or equivalent three orthogonal
                      measurements)."
                    type: object
                    properties:
                      '@id':
                        const: ada:parameter/labxctTAPP/sampleDimensionsDefault
                      '@type':
                        const:
                        - schema:PropertyValueSpecification
                      schema:valueName:
                        const: sampleDimensionsDefault
                      schema:name:
                        const: "Sample Dimensions (L \xD7 W \xD7 H)"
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
                  - $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/modules/samplingUnitSelection/schema.yaml#/$defs/Param_Procedure_preAnalysisImagingAndScreening
                allOf:
                - contains:
                    title: "Sample Dimensions (L \xD7 W \xD7 H)"
                    description: "Physical dimensions of the sample in mm, reported
                      as length \xD7 width \xD7 height (or equivalent three orthogonal
                      measurements)."
                    type: object
                    properties:
                      '@id':
                        const: ada:parameter/labxctTAPP/sampleDimensionsDefault
                      '@type':
                        const:
                        - schema:PropertyValueSpecification
                      schema:valueName:
                        const: sampleDimensionsDefault
                      schema:name:
                        const: "Sample Dimensions (L \xD7 W \xD7 H)"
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
                - contains:
                    $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/modules/samplingUnitSelection/schema.yaml#/$defs/Param_Procedure_preAnalysisImagingAndScreening
                  minContains: 0
                  maxContains: 1
      allOf:
      - contains:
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
    schema:additionalProperty:
      type: array
      items:
        anyOf:
        - title: Sample Mounting Method
          description: "Method used to mount or hold the sample on the instrument
            rotation stage. Mounting material should transmit X-rays at the selected
            voltage without dominating beam attenuation. Report the holder CLASS from
            the list and name the specific vessel or material alongside it \u2014
            'Tube or vial \u2014 1 cm plastic straw', not 'Tube or vial'. Where the
            sample is sealed or bagged inside a further holder for contamination control,
            record both layers. Report any adhesive, support material and alignment
            aids used."
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/sampleMountingMethodDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: sampleMountingMethodDefault
            schema:name:
              const: Sample Mounting Method
            ada:dataType:
              const: string
            ada:fieldScope:
              const: session
            schema:readonlyValue:
              const: false
            ada:tier:
              const: R
            schema:defaultValue:
              anyOf:
              - type: string
                enum:
                - Free-standing on stage pin
                - Free-standing without holder
                - Tube or vial
                - Glass capillary
                - Sealed bag or wrap
                - Embedded or adhered
                - On a flat support or substrate
                - Fixed to the stage or gantry
                - N/A
                - None
                - missing
              - type: string
            schema:inDefinedTermSet:
              const:
                '@id': ada:vocab/sample-mounting-method
          required:
          - '@id'
          - '@type'
          - schema:valueName
          - schema:name
          - ada:dataType
          - ada:fieldScope
        - title: X-ray Tube Anode Material
          description: Material of the X-ray tube anode (target).
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/xRayTubeAnodeMaterial
            '@type':
              const:
              - schema:PropertyValue
            schema:propertyID:
              const:
              - '@id': ada:parameter/labxctTAPP/xRayTubeAnodeMaterial
            schema:name:
              const: X-ray Tube Anode Material
            schema:value:
              type: string
            schema:inDefinedTermSet:
              const:
                '@id': ada:vocab/x-ray-tube-anode-material
          required:
          - '@id'
          - '@type'
          - schema:propertyID
          - schema:name
          - schema:value
          readOnly: true
        - title: Detector Array Size
          description: "Number of pixels in the detector array (width \xD7 height)."
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/detectorArraySize
            '@type':
              const:
              - schema:PropertyValue
            schema:propertyID:
              const:
              - '@id': ada:parameter/labxctTAPP/detectorArraySize
            schema:name:
              const: Detector Array Size
            schema:value:
              type: string
          required:
          - '@id'
          - '@type'
          - schema:propertyID
          - schema:name
          - schema:value
          readOnly: true
        - title: Detector Pixel Size
          description: Physical size of a single pixel on the detector in micrometres.
            This is a fixed hardware property of the detector array, distinct from
            the reconstructed voxel size (which depends on geometric magnification
            and binning).
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/detectorPixelSize
            '@type':
              const:
              - schema:PropertyValue
            schema:propertyID:
              const:
              - '@id': ada:parameter/labxctTAPP/detectorPixelSize
            schema:name:
              const: Detector Pixel Size
            schema:value:
              anyOf:
              - type: number
              - type: string
            schema:unitText:
              type: string
          required:
          - '@id'
          - '@type'
          - schema:propertyID
          - schema:name
          - schema:value
          - schema:unitText
          readOnly: true
        - title: Optical Objective
          description: Optical magnification objective installed between the scintillator
            and CCD/CMOS detector. Applies only to instruments using optical magnification
            (e.g., Zeiss Xradia Versa series). For systems using only geometric magnification,
            report "Not applicable".
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/opticalObjective
            '@type':
              const:
              - schema:PropertyValue
            schema:propertyID:
              const:
              - '@id': ada:parameter/labxctTAPP/opticalObjective
            schema:name:
              const: Optical Objective
            schema:value:
              type: string
          required:
          - '@id'
          - '@type'
          - schema:propertyID
          - schema:name
          - schema:value
          readOnly: true
        - title: X-ray Power
          description: "X-ray tube power in watts (W). Derivable as voltage (kV) \xD7
            current (mA) = kV \xD7 \xB5A / 1000. If power was varied across samples
            within the session, report the full range applied (e.g., 7\u201313 W)."
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/xRayPowerDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: xRayPowerDefault
            schema:name:
              const: X-ray Power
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
              const: W
          required:
          - '@id'
          - '@type'
          - schema:valueName
          - schema:name
          - ada:dataType
          - ada:fieldScope
        - title: Source-to-Object Distance (SOD)
          description: Distance from the X-ray source focal spot to the centre of
            the sample rotation axis, in mm.
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/sourceToObjectDistanceDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: sourceToObjectDistanceDefault
            schema:name:
              const: Source-to-Object Distance (SOD)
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
              const: mm
          required:
          - '@id'
          - '@type'
          - schema:valueName
          - schema:name
          - ada:dataType
          - ada:fieldScope
        - title: Source-to-Detector Distance (SDD)
          description: "Distance from the X-ray source focal spot to the detector
            surface, in mm. Voxel size \u2248 detector pixel size / M (before binning;
            divide additionally by optical objective for Versa-class systems)."
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/sourceToDetectorDistanceDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: sourceToDetectorDistanceDefault
            schema:name:
              const: Source-to-Detector Distance (SDD)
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
              const: mm
          required:
          - '@id'
          - '@type'
          - schema:valueName
          - schema:name
          - ada:dataType
          - ada:fieldScope
        - title: Rotation Range
          description: Total angular range over which projection images are acquired,
            in degrees.
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/rotationRangeDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: rotationRangeDefault
            schema:name:
              const: Rotation Range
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
              const: "\xB0"
          required:
          - '@id'
          - '@type'
          - schema:valueName
          - schema:name
          - ada:dataType
          - ada:fieldScope
        - title: Number of Projections
          description: Total number of equally-spaced projection images acquired over
            the full rotation range. For Mode B (multi-volume stitching), this is
            the number per sub-volume.
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/numberOfProjectionsDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: numberOfProjectionsDefault
            schema:name:
              const: Number of Projections
            ada:dataType:
              const: integer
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
          required:
          - '@id'
          - '@type'
          - schema:valueName
          - schema:name
          - ada:dataType
          - ada:fieldScope
        - title: Rotation Step Size
          description: Angular increment between successive projection images, in
            degrees. Equal to Rotation Range divided by Number of Projections when
            both are reported; however, some sources report step size as the primary
            rotation parameter without stating the total number of projections explicitly.
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/rotationStepSizeDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: rotationStepSizeDefault
            schema:name:
              const: Rotation Step Size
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
              const: "\xB0"
          required:
          - '@id'
          - '@type'
          - schema:valueName
          - schema:name
          - ada:dataType
          - ada:fieldScope
        - title: Exposure Time per Projection
          description: "Duration of X-ray exposure for each individual projection
            image frame, in seconds. Adjustment is warranted for samples that are
            unusually dense or unusually transparent. If the exposure time was varied
            across samples within the same procedure or session, report the full range
            applied (e.g., 0.5\u20132 s)."
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/exposureTimePerProjectionDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: exposureTimePerProjectionDefault
            schema:name:
              const: Exposure Time per Projection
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
              const: s
          required:
          - '@id'
          - '@type'
          - schema:valueName
          - schema:name
          - ada:dataType
          - ada:fieldScope
        - title: Frames Averaged per Projection
          description: "Number of individual detector frames acquired and averaged
            to produce each saved projection image. The effective exposure per projection
            = exposure time per frame \xD7 frames averaged."
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/framesAveragedPerProjectionDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: framesAveragedPerProjectionDefault
            schema:name:
              const: Frames Averaged per Projection
            ada:dataType:
              const: integer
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
          required:
          - '@id'
          - '@type'
          - schema:valueName
          - schema:name
          - ada:dataType
          - ada:fieldScope
        - title: Detector Binning
          description: "Detector pixel binning factor applied during acquisition.
            Binning combines adjacent pixels (e.g., 2\xD72 combines 4 pixels into
            one)."
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/detectorBinningDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: detectorBinningDefault
            schema:name:
              const: Detector Binning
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
              enum:
              - "1\xD71 (no binning)"
              - "2\xD72"
              - "4\xD74"
              - N/A
              - None
              - missing
            schema:inDefinedTermSet:
              const:
                '@id': ada:vocab/detector-binning
          required:
          - '@id'
          - '@type'
          - schema:valueName
          - schema:name
          - ada:dataType
          - ada:fieldScope
        - title: Rotation Mode
          description: Whether projection images are acquired during continuous sample
            rotation (faster; may introduce slight motion blur at high rotation speeds)
            or at discrete step positions with the stage stationary during each exposure
            (stop-and-shoot; eliminates motion blur).
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/rotationModeDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: rotationModeDefault
            schema:name:
              const: Rotation Mode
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
              enum:
              - Step rotation (stop-and-shoot)
              - Continuous rotation
              - N/A
              - None
              - missing
            schema:inDefinedTermSet:
              const:
                '@id': ada:vocab/rotation-mode
          required:
          - '@id'
          - '@type'
          - schema:valueName
          - schema:name
          - ada:dataType
          - ada:fieldScope
        - title: Reconstruction Convolution Filter
          description: Convolution (apodization) filter kernel applied during back-projection
            reconstruction.
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/reconstructionConvolutionFilterDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: reconstructionConvolutionFilterDefault
            schema:name:
              const: Reconstruction Convolution Filter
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
        - title: Beam Hardening Correction Parameter
          description: Numerical value or setting applied in the software beam hardening
            correction algorithm for this specific analysis. Companion to Beam Hardening
            Correction Method.
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/beamHardeningCorrectionParameterDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: beamHardeningCorrectionParameterDefault
            schema:name:
              const: Beam Hardening Correction Parameter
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
        - title: Ring Artifact Correction Method
          description: Procedure specification for how ring artifacts are handled.
            Whether correction was applied and its outcome are recorded separately
            in Ring Artifact Severity and Correction Outcome, in Quality Control &
            Uncertainty (Group 6).
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/ringArtifactCorrectionMethodDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: ringArtifactCorrectionMethodDefault
            schema:name:
              const: Ring Artifact Correction Method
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
        - title: CT Number Calibration
          description: Whether the raw CT grayscale values have been calibrated to
            physically meaningful units using reference materials.
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/ctNumberCalibrationDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: ctNumberCalibrationDefault
            schema:name:
              const: CT Number Calibration
            ada:dataType:
              const: string
            ada:fieldScope:
              const: session
            schema:readonlyValue:
              const: false
            ada:tier:
              const: R
            schema:defaultValue:
              anyOf:
              - type: string
                enum:
                - "None \u2014 raw instrument grayscale"
                - Compared to MuCalc calculated LAC values (Hanna & Ketcham 2017)
                - "Calibrated to LAC (cm\u207B\xB9) using air and known mineral standards"
                - Calibrated to Hounsfield Units (HU) relative to water
                - N/A
                - missing
              - type: string
            schema:inDefinedTermSet:
              const:
                '@id': ada:vocab/ct-number-calibration
          required:
          - '@id'
          - '@type'
          - schema:valueName
          - schema:name
          - ada:dataType
          - ada:fieldScope
        - title: Segmentation Method
          description: Method and software used to separate distinct phases or features
            in the reconstructed 3D volume, turning the grayscale volume into labelled
            regions.
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/segmentationMethodDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: segmentationMethodDefault
            schema:name:
              const: Segmentation Method
            ada:dataType:
              const: string
            ada:fieldScope:
              const: session
            schema:readonlyValue:
              const: false
            ada:tier:
              const: R
            schema:defaultValue:
              anyOf:
              - type: string
                enum:
                - Global threshold (single grayscale boundary)
                - Multi-threshold (separate range per phase)
                - Manual threshold per phase
                - 'Semi-automated: threshold + morphological filtering'
                - Region growing
                - Manual tracing
                - N/A
                - None
                - missing
              - type: string
            schema:inDefinedTermSet:
              const:
                '@id': ada:vocab/segmentation-method
          required:
          - '@id'
          - '@type'
          - schema:valueName
          - schema:name
          - ada:dataType
          - ada:fieldScope
        - title: Segmentation Threshold Values or Criteria
          description: "Specific CT number range(s) or quantitative criteria used
            to define each segmented phase or feature. For LAC-calibrated datasets,
            report values in cm\u207B\xB9."
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: segmentationThresholdValuesOrCriteriaDefault
            schema:name:
              const: Segmentation Threshold Values or Criteria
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
        - title: Phase Identification Method
          description: Method used to assign reconstructed CT number ranges to specific
            mineral phases or material types. Approaches include comparison to calculated
            linear attenuation coefficients (LAC), cross-validation with independent
            analytical techniques, or empirical calibration.
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/phaseIdentificationMethodDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: phaseIdentificationMethodDefault
            schema:name:
              const: Phase Identification Method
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
        - title: VOI Selection Criteria
          description: Rules specifying how the Volume of Interest (VOI) is to be
            defined for quantitative analysis. Common criteria exclude cone-beam artifact
            zones at sample edges, beam hardening halos near dense inclusions, and
            sample holder signal. The actual VOI applied in a specific analysis is
            recorded separately at analysis level.
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/voiSelectionCriteriaDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: voiSelectionCriteriaDefault
            schema:name:
              const: VOI Selection Criteria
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
        - title: Output Bit Depth
          description: Bit depth of the reconstructed 3D volume (number of bits used
            to encode each voxel's grayscale value). Common values are 8-bit (256
            gray levels), 16-bit (65,536 gray levels), or 32-bit floating point. A
            required output bit depth may be specified if downstream analysis workflows
            depend on a consistent grayscale range.
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/outputBitDepthDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: outputBitDepthDefault
            schema:name:
              const: Output Bit Depth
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
              enum:
              - 16-bit
              - 32-bit
              - 8-bit
              - N/A
              - None
              - missing
            schema:inDefinedTermSet:
              const:
                '@id': ada:vocab/output-bit-depth
          required:
          - '@id'
          - '@type'
          - schema:valueName
          - schema:name
          - ada:dataType
          - ada:fieldScope
        - title: Partial Volume Effect Criteria
          description: "Specification of how partial volume effects (PVE) are managed
            in quantitative analysis. PVE correction can be implemented via PSF-based
            deconvolution tools such as Blob3D. Record the minimum feature size criterion
            adopted for the procedure (in voxels or \xB5m), the basis for it, the
            treatment of boundary voxels in modal abundance or size distribution calculations,
            and whether PVE correction is required or optional. State whether the
            criterion follows the Withers et al. (2021) convention \u2014 a feature
            must span at least 3 voxels to be positively identified and at least 10
            for reliable shape and volume characterisation \u2014 or is SNR-limited,
            PVE-limited or analyst-defined."
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/partialVolumeEffectCriteriaDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: partialVolumeEffectCriteriaDefault
            schema:name:
              const: Partial Volume Effect Criteria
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
        - title: Cross-Validation Procedure Requirement
          description: Specification of what independent analytical validation is
            required to confirm CT segmentation results, phase identification, or
            quantitative measurements. Common approaches include BSE imaging, SEM-EDS
            or EPMA modal analysis, He pycnometry for bulk porosity, and Raman or
            SIMS phase mapping. Record the required validation method(s) and the sampling
            fraction (e.g., every sample, one per session, or a representative subset).
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/crossValidationProcedureRequirementDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: crossValidationProcedureRequirementDefault
            schema:name:
              const: Cross-Validation Procedure Requirement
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
        - title: Detector Gain
          description: 'Gain setting of the X-ray detector during acquisition, recorded
            with its unit as the acquisition software reports it. The unit depends
            on the detector: flat-panel and CCD detectors usually report a gain in
            dB or as a factor, integrating detectors a capacitance setting in pF,
            and some software only a named preset.'
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/detectorGainDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: detectorGainDefault
            schema:name:
              const: Detector Gain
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
          title: Sample Mounting Method
          description: "Method used to mount or hold the sample on the instrument
            rotation stage. Mounting material should transmit X-rays at the selected
            voltage without dominating beam attenuation. Report the holder CLASS from
            the list and name the specific vessel or material alongside it \u2014
            'Tube or vial \u2014 1 cm plastic straw', not 'Tube or vial'. Where the
            sample is sealed or bagged inside a further holder for contamination control,
            record both layers. Report any adhesive, support material and alignment
            aids used."
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/sampleMountingMethodDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: sampleMountingMethodDefault
            schema:name:
              const: Sample Mounting Method
            ada:dataType:
              const: string
            ada:fieldScope:
              const: session
            schema:readonlyValue:
              const: false
            ada:tier:
              const: R
            schema:defaultValue:
              anyOf:
              - type: string
                enum:
                - Free-standing on stage pin
                - Free-standing without holder
                - Tube or vial
                - Glass capillary
                - Sealed bag or wrap
                - Embedded or adhered
                - On a flat support or substrate
                - Fixed to the stage or gantry
                - N/A
                - None
                - missing
              - type: string
            schema:inDefinedTermSet:
              const:
                '@id': ada:vocab/sample-mounting-method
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
          title: X-ray Tube Anode Material
          description: Material of the X-ray tube anode (target).
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/xRayTubeAnodeMaterial
            '@type':
              const:
              - schema:PropertyValue
            schema:propertyID:
              const:
              - '@id': ada:parameter/labxctTAPP/xRayTubeAnodeMaterial
            schema:name:
              const: X-ray Tube Anode Material
            schema:value:
              type: string
            schema:inDefinedTermSet:
              const:
                '@id': ada:vocab/x-ray-tube-anode-material
          required:
          - '@id'
          - '@type'
          - schema:propertyID
          - schema:name
          - schema:value
          readOnly: true
        minContains: 0
        maxContains: 1
      - contains:
          title: Detector Array Size
          description: "Number of pixels in the detector array (width \xD7 height)."
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/detectorArraySize
            '@type':
              const:
              - schema:PropertyValue
            schema:propertyID:
              const:
              - '@id': ada:parameter/labxctTAPP/detectorArraySize
            schema:name:
              const: Detector Array Size
            schema:value:
              type: string
          required:
          - '@id'
          - '@type'
          - schema:propertyID
          - schema:name
          - schema:value
          readOnly: true
        minContains: 0
        maxContains: 1
      - contains:
          title: Detector Pixel Size
          description: Physical size of a single pixel on the detector in micrometres.
            This is a fixed hardware property of the detector array, distinct from
            the reconstructed voxel size (which depends on geometric magnification
            and binning).
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/detectorPixelSize
            '@type':
              const:
              - schema:PropertyValue
            schema:propertyID:
              const:
              - '@id': ada:parameter/labxctTAPP/detectorPixelSize
            schema:name:
              const: Detector Pixel Size
            schema:value:
              anyOf:
              - type: number
              - type: string
            schema:unitText:
              type: string
          required:
          - '@id'
          - '@type'
          - schema:propertyID
          - schema:name
          - schema:value
          - schema:unitText
          readOnly: true
        minContains: 0
        maxContains: 1
      - contains:
          title: Optical Objective
          description: Optical magnification objective installed between the scintillator
            and CCD/CMOS detector. Applies only to instruments using optical magnification
            (e.g., Zeiss Xradia Versa series). For systems using only geometric magnification,
            report "Not applicable".
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/opticalObjective
            '@type':
              const:
              - schema:PropertyValue
            schema:propertyID:
              const:
              - '@id': ada:parameter/labxctTAPP/opticalObjective
            schema:name:
              const: Optical Objective
            schema:value:
              type: string
          required:
          - '@id'
          - '@type'
          - schema:propertyID
          - schema:name
          - schema:value
          readOnly: true
        minContains: 0
        maxContains: 1
      - contains:
          title: X-ray Power
          description: "X-ray tube power in watts (W). Derivable as voltage (kV) \xD7
            current (mA) = kV \xD7 \xB5A / 1000. If power was varied across samples
            within the session, report the full range applied (e.g., 7\u201313 W)."
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/xRayPowerDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: xRayPowerDefault
            schema:name:
              const: X-ray Power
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
              const: W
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
          title: Source-to-Object Distance (SOD)
          description: Distance from the X-ray source focal spot to the centre of
            the sample rotation axis, in mm.
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/sourceToObjectDistanceDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: sourceToObjectDistanceDefault
            schema:name:
              const: Source-to-Object Distance (SOD)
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
              const: mm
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
          title: Source-to-Detector Distance (SDD)
          description: "Distance from the X-ray source focal spot to the detector
            surface, in mm. Voxel size \u2248 detector pixel size / M (before binning;
            divide additionally by optical objective for Versa-class systems)."
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/sourceToDetectorDistanceDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: sourceToDetectorDistanceDefault
            schema:name:
              const: Source-to-Detector Distance (SDD)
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
              const: mm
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
          title: Rotation Range
          description: Total angular range over which projection images are acquired,
            in degrees.
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/rotationRangeDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: rotationRangeDefault
            schema:name:
              const: Rotation Range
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
              const: "\xB0"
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
          title: Number of Projections
          description: Total number of equally-spaced projection images acquired over
            the full rotation range. For Mode B (multi-volume stitching), this is
            the number per sub-volume.
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/numberOfProjectionsDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: numberOfProjectionsDefault
            schema:name:
              const: Number of Projections
            ada:dataType:
              const: integer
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
          title: Rotation Step Size
          description: Angular increment between successive projection images, in
            degrees. Equal to Rotation Range divided by Number of Projections when
            both are reported; however, some sources report step size as the primary
            rotation parameter without stating the total number of projections explicitly.
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/rotationStepSizeDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: rotationStepSizeDefault
            schema:name:
              const: Rotation Step Size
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
              const: "\xB0"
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
          title: Exposure Time per Projection
          description: "Duration of X-ray exposure for each individual projection
            image frame, in seconds. Adjustment is warranted for samples that are
            unusually dense or unusually transparent. If the exposure time was varied
            across samples within the same procedure or session, report the full range
            applied (e.g., 0.5\u20132 s)."
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/exposureTimePerProjectionDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: exposureTimePerProjectionDefault
            schema:name:
              const: Exposure Time per Projection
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
              const: s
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
          title: Frames Averaged per Projection
          description: "Number of individual detector frames acquired and averaged
            to produce each saved projection image. The effective exposure per projection
            = exposure time per frame \xD7 frames averaged."
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/framesAveragedPerProjectionDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: framesAveragedPerProjectionDefault
            schema:name:
              const: Frames Averaged per Projection
            ada:dataType:
              const: integer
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
          title: Detector Binning
          description: "Detector pixel binning factor applied during acquisition.
            Binning combines adjacent pixels (e.g., 2\xD72 combines 4 pixels into
            one)."
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/detectorBinningDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: detectorBinningDefault
            schema:name:
              const: Detector Binning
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
              enum:
              - "1\xD71 (no binning)"
              - "2\xD72"
              - "4\xD74"
              - N/A
              - None
              - missing
            schema:inDefinedTermSet:
              const:
                '@id': ada:vocab/detector-binning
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
          title: Rotation Mode
          description: Whether projection images are acquired during continuous sample
            rotation (faster; may introduce slight motion blur at high rotation speeds)
            or at discrete step positions with the stage stationary during each exposure
            (stop-and-shoot; eliminates motion blur).
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/rotationModeDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: rotationModeDefault
            schema:name:
              const: Rotation Mode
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
              enum:
              - Step rotation (stop-and-shoot)
              - Continuous rotation
              - N/A
              - None
              - missing
            schema:inDefinedTermSet:
              const:
                '@id': ada:vocab/rotation-mode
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
          title: Reconstruction Convolution Filter
          description: Convolution (apodization) filter kernel applied during back-projection
            reconstruction.
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/reconstructionConvolutionFilterDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: reconstructionConvolutionFilterDefault
            schema:name:
              const: Reconstruction Convolution Filter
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
      - contains:
          title: Beam Hardening Correction Parameter
          description: Numerical value or setting applied in the software beam hardening
            correction algorithm for this specific analysis. Companion to Beam Hardening
            Correction Method.
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/beamHardeningCorrectionParameterDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: beamHardeningCorrectionParameterDefault
            schema:name:
              const: Beam Hardening Correction Parameter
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
      - contains:
          title: Ring Artifact Correction Method
          description: Procedure specification for how ring artifacts are handled.
            Whether correction was applied and its outcome are recorded separately
            in Ring Artifact Severity and Correction Outcome, in Quality Control &
            Uncertainty (Group 6).
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/ringArtifactCorrectionMethodDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: ringArtifactCorrectionMethodDefault
            schema:name:
              const: Ring Artifact Correction Method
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
      - contains:
          title: CT Number Calibration
          description: Whether the raw CT grayscale values have been calibrated to
            physically meaningful units using reference materials.
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/ctNumberCalibrationDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: ctNumberCalibrationDefault
            schema:name:
              const: CT Number Calibration
            ada:dataType:
              const: string
            ada:fieldScope:
              const: session
            schema:readonlyValue:
              const: false
            ada:tier:
              const: R
            schema:defaultValue:
              anyOf:
              - type: string
                enum:
                - "None \u2014 raw instrument grayscale"
                - Compared to MuCalc calculated LAC values (Hanna & Ketcham 2017)
                - "Calibrated to LAC (cm\u207B\xB9) using air and known mineral standards"
                - Calibrated to Hounsfield Units (HU) relative to water
                - N/A
                - missing
              - type: string
            schema:inDefinedTermSet:
              const:
                '@id': ada:vocab/ct-number-calibration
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
          title: Segmentation Method
          description: Method and software used to separate distinct phases or features
            in the reconstructed 3D volume, turning the grayscale volume into labelled
            regions.
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/segmentationMethodDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: segmentationMethodDefault
            schema:name:
              const: Segmentation Method
            ada:dataType:
              const: string
            ada:fieldScope:
              const: session
            schema:readonlyValue:
              const: false
            ada:tier:
              const: R
            schema:defaultValue:
              anyOf:
              - type: string
                enum:
                - Global threshold (single grayscale boundary)
                - Multi-threshold (separate range per phase)
                - Manual threshold per phase
                - 'Semi-automated: threshold + morphological filtering'
                - Region growing
                - Manual tracing
                - N/A
                - None
                - missing
              - type: string
            schema:inDefinedTermSet:
              const:
                '@id': ada:vocab/segmentation-method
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
          title: Segmentation Threshold Values or Criteria
          description: "Specific CT number range(s) or quantitative criteria used
            to define each segmented phase or feature. For LAC-calibrated datasets,
            report values in cm\u207B\xB9."
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/segmentationThresholdValuesOrCriteriaDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: segmentationThresholdValuesOrCriteriaDefault
            schema:name:
              const: Segmentation Threshold Values or Criteria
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
      - contains:
          title: Phase Identification Method
          description: Method used to assign reconstructed CT number ranges to specific
            mineral phases or material types. Approaches include comparison to calculated
            linear attenuation coefficients (LAC), cross-validation with independent
            analytical techniques, or empirical calibration.
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/phaseIdentificationMethodDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: phaseIdentificationMethodDefault
            schema:name:
              const: Phase Identification Method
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
      - contains:
          title: VOI Selection Criteria
          description: Rules specifying how the Volume of Interest (VOI) is to be
            defined for quantitative analysis. Common criteria exclude cone-beam artifact
            zones at sample edges, beam hardening halos near dense inclusions, and
            sample holder signal. The actual VOI applied in a specific analysis is
            recorded separately at analysis level.
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/voiSelectionCriteriaDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: voiSelectionCriteriaDefault
            schema:name:
              const: VOI Selection Criteria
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
      - contains:
          title: Output Bit Depth
          description: Bit depth of the reconstructed 3D volume (number of bits used
            to encode each voxel's grayscale value). Common values are 8-bit (256
            gray levels), 16-bit (65,536 gray levels), or 32-bit floating point. A
            required output bit depth may be specified if downstream analysis workflows
            depend on a consistent grayscale range.
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/outputBitDepthDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: outputBitDepthDefault
            schema:name:
              const: Output Bit Depth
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
              enum:
              - 16-bit
              - 32-bit
              - 8-bit
              - N/A
              - None
              - missing
            schema:inDefinedTermSet:
              const:
                '@id': ada:vocab/output-bit-depth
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
          title: Partial Volume Effect Criteria
          description: "Specification of how partial volume effects (PVE) are managed
            in quantitative analysis. PVE correction can be implemented via PSF-based
            deconvolution tools such as Blob3D. Record the minimum feature size criterion
            adopted for the procedure (in voxels or \xB5m), the basis for it, the
            treatment of boundary voxels in modal abundance or size distribution calculations,
            and whether PVE correction is required or optional. State whether the
            criterion follows the Withers et al. (2021) convention \u2014 a feature
            must span at least 3 voxels to be positively identified and at least 10
            for reliable shape and volume characterisation \u2014 or is SNR-limited,
            PVE-limited or analyst-defined."
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/partialVolumeEffectCriteriaDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: partialVolumeEffectCriteriaDefault
            schema:name:
              const: Partial Volume Effect Criteria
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
      - contains:
          title: Cross-Validation Procedure Requirement
          description: Specification of what independent analytical validation is
            required to confirm CT segmentation results, phase identification, or
            quantitative measurements. Common approaches include BSE imaging, SEM-EDS
            or EPMA modal analysis, He pycnometry for bulk porosity, and Raman or
            SIMS phase mapping. Record the required validation method(s) and the sampling
            fraction (e.g., every sample, one per session, or a representative subset).
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/crossValidationProcedureRequirementDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: crossValidationProcedureRequirementDefault
            schema:name:
              const: Cross-Validation Procedure Requirement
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
      - contains:
          title: Detector Gain
          description: 'Gain setting of the X-ray detector during acquisition, recorded
            with its unit as the acquisition software reports it. The unit depends
            on the detector: flat-panel and CCD detectors usually report a gain in
            dB or as a factor, integrating detectors a capacitance setting in pF,
            and some software only a named preset.'
          type: object
          properties:
            '@id':
              const: ada:parameter/labxctTAPP/detectorGainDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: detectorGainDefault
            schema:name:
              const: Detector Gain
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
    ada:xRaySourceConfiguration:
      description: Focal spot geometry and scale of the X-ray tube.
      anyOf:
      - type: string
        enum:
        - Reflection target, microfocal
        - Reflection target, rotating (high-power)
        - Transmission target, nanofocal
        - N/A
        - None
        - missing
      - type: string
      schema:inDefinedTermSet: ada:vocab/x-ray-source-configuration
      readOnly: true
    ada:detectorType:
      description: Type of X-ray detector used to record projection images.
      anyOf:
      - type: string
        enum:
        - Flat-panel (amorphous silicon, a-Si)
        - CCD + scintillator (with optical objective)
        - CMOS + scintillator
        - N/A
        - None
        - missing
      - type: string
      schema:inDefinedTermSet: ada:vocab/x-ray-detector-type
      readOnly: true
    schema:instrument:
      type: array
      items:
        type: object
        allOf:
        - if:
            properties:
              ada:toolRole:
                const: dataReduction
            required:
            - ada:toolRole
          then:
            properties:
              schema:name:
                description: Software used to reconstruct 2D projection images into
                  a 3D CT volume, including version number.
                anyOf:
                - type: string
                - type: array
                  items:
                    type: string
            required:
            - schema:name
        - if:
            properties:
              schema:additionalType:
                contains:
                  const: XCT
                schema:inDefinedTermSet: ada:vocab/instrumentType
            required:
            - schema:additionalType
          then:
            properties:
              ada:acceleratingVoltageDefault:
                description: "X-ray tube accelerating voltage in kilovolts (kV). If
                  the voltage was varied across samples within the same procedure
                  or session, report the full range applied (e.g., 90\u2013115 kV).
                  Note: some sources report this parameter as 'X keV' (maximum Bremsstrahlung
                  photon energy) rather than 'X kV' (tube voltage). For polychromatic
                  lab XCT, these are numerically equivalent: E_max [keV] = V [kV].
                  Record the value as originally reported, and add a parenthetical
                  note if the unit used is keV."
                anyOf:
                - type: number
                - type: string
              ada:tubeCurrentDefault:
                description: "X-ray tube current in microamperes (\xB5A). If the current
                  was varied across samples within the same procedure or session,
                  report the full range applied (e.g., 65\u2013115 \xB5A)."
                anyOf:
                - type: number
                - type: string
              ada:xRayPreFilterDefault:
                description: Material and thickness of the beam-hardening filter placed
                  between the X-ray source and the sample. Both filter material and
                  thickness must be reported. Instrument-proprietary filter codes
                  should be decoded where possible.
                anyOf:
                - type: string
                - type: array
                  items:
                    type: string
              ada:voxelSizeDefault:
                description: "Isotropic voxel edge length of the reconstructed 3D
                  volume in micrometres. The target voxel size is set based on the
                  smallest feature to be resolved (target voxel size \u2264 ~1/3 of
                  that feature size; see the criterion recorded under Partial Volume
                  Effect Criteria). Record the achieved voxel size as reported by
                  the reconstruction software, which may differ slightly from the
                  target due to final geometric calibration."
                anyOf:
                - type: number
                - type: string
              schema:manufacturer:
                type: object
                properties:
                  schema:name:
                    description: Manufacturer of the instrument that performs the
                      measurement, recorded as a controlled value. Where a procedure
                      couples a sample-introduction system to an analysing instrument,
                      this records the analysing instrument. Instrument Model gives
                      the specific designation.
                    type: string
                    enum:
                    - Nikon
                    - Zeiss
                    - Bruker
                    - GE / Waygate
                    - North Star Imaging
                    - RX Solutions
                    - Custom-built
                    - Unknown
                    - N/A
                    - None
                    - missing
                    readOnly: true
                required:
                - schema:name
              schema:model:
                type: object
                properties:
                  schema:name:
                    description: Model designation of the instrument that performs
                      the measurement, including any generation or configuration suffix.
                      Conventionally written with the manufacturer name included;
                      Instrument Manufacturer records the vendor separately, as a
                      controlled value, so that procedures remain findable by vendor.
                    type: string
                    readOnly: true
                required:
                - schema:name
            required:
            - ada:acceleratingVoltageDefault
            - ada:tubeCurrentDefault
            - ada:voxelSizeDefault
            - ada:xRayPreFilterDefault
            - schema:manufacturer
            - schema:model
        - if:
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
          then:
            required:
            - ada:toolRole
      allOf:
      - contains:
          properties:
            schema:additionalType:
              contains:
                const: XCT
              schema:inDefinedTermSet: ada:vocab/instrumentType
          required:
          - schema:additionalType
    schema:actionProcess:
      type: object
      properties:
        schema:step:
          type: array
          items:
            type: object
            allOf:
            - $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/tappDefinition/schema.yaml#/$defs/WorkflowStep
            - if:
                properties:
                  schema:name:
                    const: Data processing
                required:
                - schema:name
              then:
                properties:
                  schema:additionalProperty:
                    type: array
                    items:
                      anyOf:
                      - title: Flat Field Correction
                        description: Whether dark-field (detector read with X-ray
                          source off; electronic noise baseline) and bright-field
                          (source on, no sample; gain calibration) reference images
                          are acquired and applied to normalize detector response
                          before reconstruction.
                        type: object
                        properties:
                          '@id':
                            const: ada:parameter/labxctTAPP/flatFieldCorrectionDefault
                          '@type':
                            const:
                            - schema:PropertyValueSpecification
                          schema:valueName:
                            const: flatFieldCorrectionDefault
                          schema:name:
                            const: Flat Field Correction
                          ada:dataType:
                            const: string
                          ada:fieldScope:
                            const: session
                          schema:readonlyValue:
                            const: false
                          ada:tier:
                            const: R
                          schema:defaultValue:
                            anyOf:
                            - type: string
                              enum:
                              - "Yes \u2014 flat-field applied; residual Poisson noise
                                from flat-fielding noted"
                              - "No \u2014 flux normalization not applied"
                              - N/A
                              - None
                              - missing
                            - type: string
                          schema:inDefinedTermSet:
                            const:
                              '@id': ada:vocab/flat-field-correction
                        required:
                        - '@id'
                        - '@type'
                        - schema:valueName
                        - schema:name
                        - ada:dataType
                        - ada:fieldScope
                      - title: Sub-volume Stitching and Registration Method
                        description: Method used to register adjacent sub-volume datasets
                          to each other and stitch them into a single continuous 3D
                          volume. Report the alignment strategy (manual, automated,
                          fiducial-based), the software used, and any correction steps
                          applied. Where rotational mismatch has been corrected via
                          raw projection re-alignment, document it here.
                        type: object
                        properties:
                          '@id':
                            const: ada:parameter/labxctTAPP/subVolumeStitchingAndRegistrationMethodDefault
                          '@type':
                            const:
                            - schema:PropertyValueSpecification
                          schema:valueName:
                            const: subVolumeStitchingAndRegistrationMethodDefault
                          schema:name:
                            const: Sub-volume Stitching and Registration Method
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
                      - $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/modules/core/schema.yaml#/$defs/Param_Procedure_constantsReferenceValues
                    allOf:
                    - contains:
                        title: Flat Field Correction
                        description: Whether dark-field (detector read with X-ray
                          source off; electronic noise baseline) and bright-field
                          (source on, no sample; gain calibration) reference images
                          are acquired and applied to normalize detector response
                          before reconstruction.
                        type: object
                        properties:
                          '@id':
                            const: ada:parameter/labxctTAPP/flatFieldCorrectionDefault
                          '@type':
                            const:
                            - schema:PropertyValueSpecification
                          schema:valueName:
                            const: flatFieldCorrectionDefault
                          schema:name:
                            const: Flat Field Correction
                          ada:dataType:
                            const: string
                          ada:fieldScope:
                            const: session
                          schema:readonlyValue:
                            const: false
                          ada:tier:
                            const: R
                          schema:defaultValue:
                            anyOf:
                            - type: string
                              enum:
                              - "Yes \u2014 flat-field applied; residual Poisson noise
                                from flat-fielding noted"
                              - "No \u2014 flux normalization not applied"
                              - N/A
                              - None
                              - missing
                            - type: string
                          schema:inDefinedTermSet:
                            const:
                              '@id': ada:vocab/flat-field-correction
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
                        title: Sub-volume Stitching and Registration Method
                        description: Method used to register adjacent sub-volume datasets
                          to each other and stitch them into a single continuous 3D
                          volume. Report the alignment strategy (manual, automated,
                          fiducial-based), the software used, and any correction steps
                          applied. Where rotational mismatch has been corrected via
                          raw projection re-alignment, document it here.
                        type: object
                        properties:
                          '@id':
                            const: ada:parameter/labxctTAPP/subVolumeStitchingAndRegistrationMethodDefault
                          '@type':
                            const:
                            - schema:PropertyValueSpecification
                          schema:valueName:
                            const: subVolumeStitchingAndRegistrationMethodDefault
                          schema:name:
                            const: Sub-volume Stitching and Registration Method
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
                    - contains:
                        $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/modules/core/schema.yaml#/$defs/Param_Procedure_constantsReferenceValues
                      minContains: 0
                      maxContains: 1
          allOf:
          - contains:
              properties:
                schema:name:
                  const: Data processing
              required:
              - schema:name
    ada:minimumSubVolumeOverlap:
      description: Minimum number of reconstructed slices that must overlap between
        adjacent sub-volumes in a stitched dataset.
      anyOf:
      - type: integer
      - type: string
      readOnly: true
    ada:reconstructionAlgorithm:
      description: Mathematical algorithm used to reconstruct the 3D CT volume from
        2D projection images.
      anyOf:
      - type: string
        enum:
        - FDK (Feldkamp-Davis-Kress, cone-beam)
        - FBP (filtered back-projection, parallel-beam)
        - Iterative reconstruction
        - SART
        - N/A
        - None
        - missing
      - type: string
      schema:inDefinedTermSet: ada:vocab/reconstruction-algorithm
      readOnly: true
    ada:beamHardeningCorrectionMethod:
      description: Strategy used to reduce beam hardening artifacts caused by preferential
        attenuation of low-energy photons in polychromatic cone-beam XCT. The specific
        correction parameter value is recorded separately.
      anyOf:
      - type: string
        enum:
        - Hardware pre-filtering only (no software correction)
        - Software polynomial correction (instrument-specific algorithm)
        - Ketcham & Hanna (2014) iterative BH correction
        - None applied
        - N/A
        - missing
      - type: string
      schema:inDefinedTermSet: ada:vocab/beam-hardening-correction-method
      readOnly: true
    ada:outputDataFormatDefault:
      description: File format of the reconstructed CT volume as output by the reconstruction
        software. Bit depth is recorded separately in Output Bit Depth.
      anyOf:
      - type: string
        enum:
        - TIFF image stack
        - VGI/VOL (VGStudio)
        - RAW volume
        - DICOM
        - N/A
        - None
        - missing
      - type: string
      schema:inDefinedTermSet: ada:vocab/output-data-format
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
    ada:analyticalMode:
      type: array
      items:
        type: string
        enum:
        - Single-volume
        - Multi-volume stitching
  required:
  - ada:targetFeature
  - ada:applicableSampleDimensionRange
  - ada:xRaySourceConfiguration
  - ada:detectorType
  - ada:minimumSubVolumeOverlap
  - ada:reconstructionAlgorithm
  - ada:beamHardeningCorrectionMethod
  - ada:outputDataFormatDefault
x-bblocks-metadata:
  itemIdentifier: ogch.techniqueProfile.geochemProfile.XCT.tapp
  register: https://amds-ldeo.github.io/geochemBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-18'

```

Links to the schema:

* YAML version: [schema.yaml](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/XCT/tapp/schema.json)
* JSON version: [schema.json](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/XCT/tapp/schema.yaml)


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
[context.jsonld](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/XCT/tapp/context.jsonld)

## Sources

* [Lab-XCT_TAPP_v8.xlsx (TAPP worksheet)](https://github.com/amds-ldeo/geochemBuildingBlocks/tree/main/docs)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/amds-ldeo/geochemBuildingBlocks](https://github.com/amds-ldeo/geochemBuildingBlocks)
* Path: `_sources/techniqueProfile/geochemProfile/XCT/tapp`

