
# FIB-SEM Technique-Aligned Protocol Profile (semFibsemTAPP) (Schema)

`ogch.techniqueProfile.geochemProfile.SEM-FIBSEM.tapp` *v0.1*

Focused-ion-beam SEM (FIB-SEM tomography, TEM lamella prep) extension of the base TAPP definition. Basic protocol-tier fields are required top-level ada: properties; Advanced protocol-tier fields are schema:additionalProperty[] entries. No ada:targetSpeciesTemplate. Generated from docs/SEM_FIBSEM_TAPP_v4.xlsx by tools/build_tapp.py.

[*Status*](http://www.opengis.net/def/status): Under development

## Examples

### semFibsemTAPP example Garvie2008
semFibsemTAPP instance derived from Garvie et al. 2008 | Tagish Lake (C2) nanoglobules | TEM Sample Preparation (FIB, FEI Nova 200 NanoLab).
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
  "@id": "ex:semFibsemTAPP-Garvie2008",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "semFibsem protocol — Garvie2008",
  "schema:description": "semFibsemTAPP instance derived from Garvie et al. 2008 | Tagish Lake (C2) nanoglobules | TEM Sample Preparation (FIB, FEI Nova 200 NanoLab) (publication column of SEM_FIBSEM_TAPP_v47.csv).",
  "ada:targetMaterialTemplate": {
    "ada:defaultTargetMaterials": [
      "carbonaceous nanoglobules"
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
  "ada:samplingUnitSelectionCriteriaDefault": "N — the paper claims the capability without stating a rule: \"The rapid site-specific cross-sectioning capabilities of the FIB allow the preservation of the internal morphology of the nanoglobules\" (p.1), but which globules were sectioned is not said",
  "schema:instrument": [
    {
      "schema:additionalType": [
        "SEM",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "schema:manufacturer": {
        "schema:name": "FEI / Thermo Fisher Scientific",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Nova 200 NanoLab DualBeam",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "schema:hasPart": [
        {
          "schema:additionalType": [
            "Electron Source",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:description": "Unknown",
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Garvie2008/instrument/SEM/part/Electron-Source"
        },
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "BSE Detector",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Garvie2008/instrument/SEM/part/BSE-Detector"
        },
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "SE Detector",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Garvie2008/instrument/SEM/part/SE-Detector"
        }
      ],
      "schema:description": "FIB-SEM dual-beam",
      "ada:workingDistanceDefault": "5.4 mm (eucentric height for electron and ion columns)",
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "ada:acceleratingVoltageDefault": -9999,
      "ada:mappingBeamCurrentDefault": -9999,
      "@id": "ex:semFibsemTAPP-Garvie2008/instrument/SEM"
    },
    {
      "schema:additionalType": [
        "FIBSEM",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "schema:hasPart": [
        {
          "schema:additionalType": [
            "Ion Beam Source",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "Gallium LMIS (Ga+)",
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "@id": "ex:semFibsemTAPP-Garvie2008/instrument/FIBSEM/part/Ion-Beam-Source"
        }
      ],
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "@id": "ex:semFibsemTAPP-Garvie2008/instrument/FIBSEM"
    }
  ],
  "ada:reportedPropertyTemplate": {
    "ada:reportedPropertyDeclaration": "internal structure of the sectioned globules (nominal) — Internal structure of the sectioned globules (nominal) — \"The FIB-SEM analysis shows that the globules range from solid to hollow. Some hollow globules show a central open core, with adjoining smaller cores\" (p.1)",
    "ada:defaultReportedProperties": [
      "internal structure of the sectioned globules (nominal)"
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
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "ada:coarseMillingConditionsDefault": "30 kV, 10 pA Ga beam",
        "schema:description": "HCl and HF acid dissolution residue from pristine Tagish Lake pieces; deposited on lacey C TEM grid attached to Al-SEM stub; uncoated",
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
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Ion milling",
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 3,
        "schema:description": "no value available: schema:description"
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "FIB-SEM analytical workflow"
  },
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "School of Earth and Space Exploration / School of Materials, Arizona State University"
  },
  "schema:relatedLink": [
    {
      "schema:linkRelationship": "coupledTechnique",
      "schema:target": {
        "schema:name": "SE Imaging (same instrument, pre- and post-FIB milling)"
      },
      "@type": [
        "schema:CreativeWork"
      ],
      "schema:url": "http://www.opengis.net/def/nil/OGC/0/missing"
    }
  ],
  "ada:samplingUnitType": "Grain (individual nanoglobule) > Sub-volume (FIB cross-section) — \"The internal structure of the globules was investigated after sectioning by focused ion beam (FIB) milling\" (p.1)",
  "ada:analyticalMode": [
    "TEM Sample Preparation"
  ],
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "semFibsem",
      "schema:termCode": "semFibsem"
    }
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
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/SEM-FIBSEM/tapp/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ada": "https://ada.astromat.org/metadata/",
      "ex": "https://example.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "prov": "http://www.w3.org/ns/prov#"
    }
  ],
  "@id": "ex:semFibsemTAPP-Garvie2008",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "semFibsem protocol \u2014 Garvie2008",
  "schema:description": "semFibsemTAPP instance derived from Garvie et al. 2008 | Tagish Lake (C2) nanoglobules | TEM Sample Preparation (FIB, FEI Nova 200 NanoLab) (publication column of SEM_FIBSEM_TAPP_v47.csv).",
  "ada:targetMaterialTemplate": {
    "ada:defaultTargetMaterials": [
      "carbonaceous nanoglobules"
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
  "ada:samplingUnitSelectionCriteriaDefault": "N \u2014 the paper claims the capability without stating a rule: \"The rapid site-specific cross-sectioning capabilities of the FIB allow the preservation of the internal morphology of the nanoglobules\" (p.1), but which globules were sectioned is not said",
  "schema:instrument": [
    {
      "schema:additionalType": [
        "SEM",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "schema:manufacturer": {
        "schema:name": "FEI / Thermo Fisher Scientific",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Nova 200 NanoLab DualBeam",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "schema:hasPart": [
        {
          "schema:additionalType": [
            "Electron Source",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:description": "Unknown",
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Garvie2008/instrument/SEM/part/Electron-Source"
        },
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "BSE Detector",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Garvie2008/instrument/SEM/part/BSE-Detector"
        },
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "SE Detector",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Garvie2008/instrument/SEM/part/SE-Detector"
        }
      ],
      "schema:description": "FIB-SEM dual-beam",
      "ada:workingDistanceDefault": "5.4 mm (eucentric height for electron and ion columns)",
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "ada:acceleratingVoltageDefault": -9999,
      "ada:mappingBeamCurrentDefault": -9999,
      "@id": "ex:semFibsemTAPP-Garvie2008/instrument/SEM"
    },
    {
      "schema:additionalType": [
        "FIBSEM",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "schema:hasPart": [
        {
          "schema:additionalType": [
            "Ion Beam Source",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "Gallium LMIS (Ga+)",
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "@id": "ex:semFibsemTAPP-Garvie2008/instrument/FIBSEM/part/Ion-Beam-Source"
        }
      ],
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "@id": "ex:semFibsemTAPP-Garvie2008/instrument/FIBSEM"
    }
  ],
  "ada:reportedPropertyTemplate": {
    "ada:reportedPropertyDeclaration": "internal structure of the sectioned globules (nominal) \u2014 Internal structure of the sectioned globules (nominal) \u2014 \"The FIB-SEM analysis shows that the globules range from solid to hollow. Some hollow globules show a central open core, with adjoining smaller cores\" (p.1)",
    "ada:defaultReportedProperties": [
      "internal structure of the sectioned globules (nominal)"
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
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "ada:coarseMillingConditionsDefault": "30 kV, 10 pA Ga beam",
        "schema:description": "HCl and HF acid dissolution residue from pristine Tagish Lake pieces; deposited on lacey C TEM grid attached to Al-SEM stub; uncoated",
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
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Ion milling",
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 3,
        "schema:description": "no value available: schema:description"
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "FIB-SEM analytical workflow"
  },
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "School of Earth and Space Exploration / School of Materials, Arizona State University"
  },
  "schema:relatedLink": [
    {
      "schema:linkRelationship": "coupledTechnique",
      "schema:target": {
        "schema:name": "SE Imaging (same instrument, pre- and post-FIB milling)"
      },
      "@type": [
        "schema:CreativeWork"
      ],
      "schema:url": "http://www.opengis.net/def/nil/OGC/0/missing"
    }
  ],
  "ada:samplingUnitType": "Grain (individual nanoglobule) > Sub-volume (FIB cross-section) \u2014 \"The internal structure of the globules was investigated after sectioning by focused ion beam (FIB) milling\" (p.1)",
  "ada:analyticalMode": [
    "TEM Sample Preparation"
  ],
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "semFibsem",
      "schema:termCode": "semFibsem"
    }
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

ex:semFibsemTAPP-Garvie2008 a schema1:Action,
        schema1:HowTo,
        prov:Plan,
        ada:TAPPDefinition,
        bios:LabProtocol ;
    schema1:actionProcess [ a schema1:HowTo ;
            schema1:name "FIB-SEM analytical workflow" ;
            schema1:step [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "HCl and HF acid dissolution residue from pristine Tagish Lake pieces; deposited on lacey C TEM grid attached to Al-SEM stub; uncoated" ;
                    schema1:name "Sample preparation" ;
                    schema1:position 1 ;
                    ada:coarseMillingConditionsDefault "30 kV, 10 pA Ga beam" ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "no value available: schema:description" ;
                    schema1:name "Ion milling" ;
                    schema1:position 3 ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:name "Data processing" ;
                    schema1:position 2 ] ] ;
    schema1:datePublished "no value available: schema:datePublished" ;
    schema1:description "semFibsemTAPP instance derived from Garvie et al. 2008 | Tagish Lake (C2) nanoglobules | TEM Sample Preparation (FIB, FEI Nova 200 NanoLab) (publication column of SEM_FIBSEM_TAPP_v47.csv)." ;
    schema1:instrument <https://example.org/semFibsemTAPP-Garvie2008/instrument/FIBSEM>,
        <https://example.org/semFibsemTAPP-Garvie2008/instrument/SEM> ;
    schema1:location [ a schema1:Place ;
            schema1:name "School of Earth and Space Exploration / School of Materials, Arizona State University" ] ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:name "semFibsem" ;
            schema1:termCode "semFibsem" ] ;
    schema1:name "semFibsem protocol — Garvie2008" ;
    schema1:relatedLink [ a schema1:CreativeWork ;
            schema1:linkRelationship "coupledTechnique" ;
            schema1:target [ schema1:name "SE Imaging (same instrument, pre- and post-FIB milling)" ] ;
            schema1:url "http://www.opengis.net/def/nil/OGC/0/missing" ] ;
    ada:analyticalMode "TEM Sample Preparation" ;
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
    ada:reportedPropertyTemplate [ ada:defaultReportedProperties "internal structure of the sectioned globules (nominal)" ;
            ada:reportedPropertyColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "reportedProperty" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ;
            ada:reportedPropertyDeclaration "internal structure of the sectioned globules (nominal) — Internal structure of the sectioned globules (nominal) — \"The FIB-SEM analysis shows that the globules range from solid to hollow. Some hollow globules show a central open core, with adjoining smaller cores\" (p.1)" ] ;
    ada:samplingUnitSelectionCriteriaDefault "N — the paper claims the capability without stating a rule: \"The rapid site-specific cross-sectioning capabilities of the FIB allow the preservation of the internal morphology of the nanoglobules\" (p.1), but which globules were sectioned is not said" ;
    ada:samplingUnitType "Grain (individual nanoglobule) > Sub-volume (FIB cross-section) — \"The internal structure of the globules was investigated after sectioning by focused ion beam (FIB) milling\" (p.1)" ;
    ada:targetMaterialTemplate [ ada:defaultTargetMaterials "carbonaceous nanoglobules" ;
            ada:targetMaterialColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "targetMaterial" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ] .

<https://example.org/semFibsemTAPP-Garvie2008/instrument/FIBSEM> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "FIBSEM" ;
    schema1:hasPart <https://example.org/semFibsemTAPP-Garvie2008/instrument/FIBSEM/part/Ion-Beam-Source> ;
    schema1:name "no value available: schema:name" .

<https://example.org/semFibsemTAPP-Garvie2008/instrument/FIBSEM/part/Ion-Beam-Source> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "Ion Beam Source" ;
    schema1:name "Gallium LMIS (Ga+)" .

<https://example.org/semFibsemTAPP-Garvie2008/instrument/SEM> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "SEM" ;
    schema1:description "FIB-SEM dual-beam" ;
    schema1:hasPart <https://example.org/semFibsemTAPP-Garvie2008/instrument/SEM/part/BSE-Detector>,
        <https://example.org/semFibsemTAPP-Garvie2008/instrument/SEM/part/Electron-Source>,
        <https://example.org/semFibsemTAPP-Garvie2008/instrument/SEM/part/SE-Detector> ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "FEI / Thermo Fisher Scientific" ] ;
    schema1:model [ a schema1:ProductModel ;
            schema1:name "Nova 200 NanoLab DualBeam" ] ;
    schema1:name "no value available: schema:name" ;
    ada:acceleratingVoltageDefault -9999 ;
    ada:mappingBeamCurrentDefault -9999 ;
    ada:workingDistanceDefault "5.4 mm (eucentric height for electron and ion columns)" .

<https://example.org/semFibsemTAPP-Garvie2008/instrument/SEM/part/BSE-Detector> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "BSE Detector" ;
    schema1:name "missing" .

<https://example.org/semFibsemTAPP-Garvie2008/instrument/SEM/part/Electron-Source> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "Electron Source" ;
    schema1:description "Unknown" ;
    schema1:name "missing" .

<https://example.org/semFibsemTAPP-Garvie2008/instrument/SEM/part/SE-Detector> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "SE Detector" ;
    schema1:name "missing" .


```


### semFibsemTAPP example Liu2017
semFibsemTAPP instance derived from Liu et al. 2017 | High-rank coal (Qinshui basin) | 3D Tomography (Carl Zeiss Crossbeam 540).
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
  "@id": "ex:semFibsemTAPP-Liu2017",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "semFibsem protocol — Liu2017",
  "schema:description": "semFibsemTAPP instance derived from Liu et al. 2017 | High-rank coal (Qinshui basin) | 3D Tomography (Carl Zeiss Crossbeam 540) (publication column of SEM_FIBSEM_TAPP_v47.csv).",
  "ada:targetMaterialTemplate": {
    "ada:defaultTargetMaterials": [
      "anthracite",
      "lean coal"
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
  "ada:samplingUnitSelectionCriteriaDefault": "N — the paper states the scope of the model rather than a rule for siting the volume: it \"only focuses on the coal sample #1\" (p.8)",
  "schema:instrument": [
    {
      "schema:additionalType": [
        "SEM",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "schema:manufacturer": {
        "schema:name": "Zeiss",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Crossbeam 540",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:hasPart": [
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "BSE Detector",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Liu2017/instrument/SEM/part/BSE-Detector"
        },
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "Electron Source",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "schema:description": "missing",
          "@id": "ex:semFibsemTAPP-Liu2017/instrument/SEM/part/Electron-Source"
        },
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "SE Detector",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Liu2017/instrument/SEM/part/SE-Detector"
        }
      ],
      "schema:name": "no value available: schema:name",
      "ada:acceleratingVoltageDefault": -9999,
      "ada:mappingBeamCurrentDefault": -9999,
      "ada:workingDistanceDefault": -9999,
      "schema:description": "missing",
      "@id": "ex:semFibsemTAPP-Liu2017/instrument/SEM"
    },
    {
      "ada:toolRole": "dataReduction",
      "schema:name": "Avizo 7 (3D digital core software); Multiple-point geostatistics for pore network model",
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
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:additionalType": [
        "FIBSEM",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "schema:name": "missing",
      "schema:hasPart": [
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "Ion Beam Source",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Liu2017/instrument/FIBSEM/part/Ion-Beam-Source"
        }
      ],
      "@id": "ex:semFibsemTAPP-Liu2017/instrument/FIBSEM"
    }
  ],
  "ada:reportedPropertyTemplate": {
    "ada:reportedPropertyDeclaration": "pore volume percent by pore class (vol%); pore width (nm); pore type (nominal); pore connectivity (nominal) — Pore volume percent by pore class (vol%: macropores, mesopores, micropores — \"Volume percent of pores of these high-rank coals are dominated by mesopores of approximately 10–50 nm in width\", p.1); pore width (nm); pore type and connectivity (nominal: coalification-related vs mineral-related, \"mesopore-dominated pore network\", p.1); the 3D pore-network model reports pore connectivity for coal sample #1 (p.8)",
    "ada:defaultReportedProperties": [
      "pore volume percent by pore class (vol%)",
      "pore width (nm)",
      "pore type (nominal)",
      "pore connectivity (nominal)"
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
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:additionalProperty": [
          {
            "@id": "ada:parameter/semFibsemTAPP/protectiveCoatingDepositionDefault",
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:valueName": "protectiveCoatingDepositionDefault",
            "schema:name": "Protective Coating Deposition",
            "ada:dataType": "string",
            "ada:fieldScope": "session",
            "schema:defaultValue": "No coating applied; not sputtered with gold or other materials"
          }
        ],
        "schema:description": "Small coal pillars (~2 mm diameter, 2 mm height) drilled orthogonal to bedding; polished with cross section polisher to remove ~1-2 µm oxide layer; no coating applied",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1,
        "ada:coarseMillingConditionsDefault": "no value available: ada:coarseMillingConditionsDefault"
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
        "schema:position": 2,
        "schema:additionalProperty": []
      },
      {
        "schema:name": "Ion milling",
        "schema:additionalProperty": [
          {
            "@id": "ada:parameter/semFibsemTAPP/sliceThicknessDefault",
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:valueName": "sliceThicknessDefault",
            "schema:name": "Slice Thickness",
            "ada:dataType": "number",
            "ada:fieldScope": "session",
            "schema:defaultValue": 15,
            "schema:description": "15 nm (single layer scanning thickness = 9.0 µm total / 600 slices)"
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
        "schema:position": 3,
        "schema:description": "no value available: schema:description"
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "FIB-SEM analytical workflow"
  },
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/semFibsemTAPP/segmentationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationMethodDefault",
      "schema:name": "Segmentation Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Image denoising, binarization, and segmentation; 3D model established using Avizo 7 and Multiple-point geostatistics"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "China University of Mining and Technology, Xuzhou, China"
  },
  "schema:relatedLink": [
    {
      "schema:linkRelationship": "coupledTechnique",
      "schema:target": {
        "schema:name": "X-ray CT (Xradia 520 Versa, Carl Zeiss)"
      },
      "@type": [
        "schema:CreativeWork"
      ],
      "schema:url": "http://www.opengis.net/def/nil/OGC/0/missing"
    }
  ],
  "ada:samplingUnitType": "Sub-volume (FIB-SEM serial-sectioning volume) > Phase (pore types) — the volume supports \"a three dimensional (3D) pore network model, which was further used to characterize the pore connectivity\" (p.1), with pores classified as coalification-related and mineral-related (p.1); the model \"only focuses on the coal sample #1\" (p.8)",
  "ada:analyticalMode": [
    "3D Tomography"
  ],
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "semFibsem",
      "schema:termCode": "semFibsem"
    }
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
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/SEM-FIBSEM/tapp/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ada": "https://ada.astromat.org/metadata/",
      "ex": "https://example.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "prov": "http://www.w3.org/ns/prov#"
    }
  ],
  "@id": "ex:semFibsemTAPP-Liu2017",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "semFibsem protocol \u2014 Liu2017",
  "schema:description": "semFibsemTAPP instance derived from Liu et al. 2017 | High-rank coal (Qinshui basin) | 3D Tomography (Carl Zeiss Crossbeam 540) (publication column of SEM_FIBSEM_TAPP_v47.csv).",
  "ada:targetMaterialTemplate": {
    "ada:defaultTargetMaterials": [
      "anthracite",
      "lean coal"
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
  "ada:samplingUnitSelectionCriteriaDefault": "N \u2014 the paper states the scope of the model rather than a rule for siting the volume: it \"only focuses on the coal sample #1\" (p.8)",
  "schema:instrument": [
    {
      "schema:additionalType": [
        "SEM",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "schema:manufacturer": {
        "schema:name": "Zeiss",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Crossbeam 540",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:hasPart": [
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "BSE Detector",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Liu2017/instrument/SEM/part/BSE-Detector"
        },
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "Electron Source",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "schema:description": "missing",
          "@id": "ex:semFibsemTAPP-Liu2017/instrument/SEM/part/Electron-Source"
        },
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "SE Detector",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Liu2017/instrument/SEM/part/SE-Detector"
        }
      ],
      "schema:name": "no value available: schema:name",
      "ada:acceleratingVoltageDefault": -9999,
      "ada:mappingBeamCurrentDefault": -9999,
      "ada:workingDistanceDefault": -9999,
      "schema:description": "missing",
      "@id": "ex:semFibsemTAPP-Liu2017/instrument/SEM"
    },
    {
      "ada:toolRole": "dataReduction",
      "schema:name": "Avizo 7 (3D digital core software); Multiple-point geostatistics for pore network model",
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
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:additionalType": [
        "FIBSEM",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "schema:name": "missing",
      "schema:hasPart": [
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "Ion Beam Source",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Liu2017/instrument/FIBSEM/part/Ion-Beam-Source"
        }
      ],
      "@id": "ex:semFibsemTAPP-Liu2017/instrument/FIBSEM"
    }
  ],
  "ada:reportedPropertyTemplate": {
    "ada:reportedPropertyDeclaration": "pore volume percent by pore class (vol%); pore width (nm); pore type (nominal); pore connectivity (nominal) \u2014 Pore volume percent by pore class (vol%: macropores, mesopores, micropores \u2014 \"Volume percent of pores of these high-rank coals are dominated by mesopores of approximately 10\u201350 nm in width\", p.1); pore width (nm); pore type and connectivity (nominal: coalification-related vs mineral-related, \"mesopore-dominated pore network\", p.1); the 3D pore-network model reports pore connectivity for coal sample #1 (p.8)",
    "ada:defaultReportedProperties": [
      "pore volume percent by pore class (vol%)",
      "pore width (nm)",
      "pore type (nominal)",
      "pore connectivity (nominal)"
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
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:additionalProperty": [
          {
            "@id": "ada:parameter/semFibsemTAPP/protectiveCoatingDepositionDefault",
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:valueName": "protectiveCoatingDepositionDefault",
            "schema:name": "Protective Coating Deposition",
            "ada:dataType": "string",
            "ada:fieldScope": "session",
            "schema:defaultValue": "No coating applied; not sputtered with gold or other materials"
          }
        ],
        "schema:description": "Small coal pillars (~2 mm diameter, 2 mm height) drilled orthogonal to bedding; polished with cross section polisher to remove ~1-2 \u00b5m oxide layer; no coating applied",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1,
        "ada:coarseMillingConditionsDefault": "no value available: ada:coarseMillingConditionsDefault"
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
        "schema:position": 2,
        "schema:additionalProperty": []
      },
      {
        "schema:name": "Ion milling",
        "schema:additionalProperty": [
          {
            "@id": "ada:parameter/semFibsemTAPP/sliceThicknessDefault",
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:valueName": "sliceThicknessDefault",
            "schema:name": "Slice Thickness",
            "ada:dataType": "number",
            "ada:fieldScope": "session",
            "schema:defaultValue": 15,
            "schema:description": "15 nm (single layer scanning thickness = 9.0 \u00b5m total / 600 slices)"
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
        "schema:position": 3,
        "schema:description": "no value available: schema:description"
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "FIB-SEM analytical workflow"
  },
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/semFibsemTAPP/segmentationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationMethodDefault",
      "schema:name": "Segmentation Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Image denoising, binarization, and segmentation; 3D model established using Avizo 7 and Multiple-point geostatistics"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "China University of Mining and Technology, Xuzhou, China"
  },
  "schema:relatedLink": [
    {
      "schema:linkRelationship": "coupledTechnique",
      "schema:target": {
        "schema:name": "X-ray CT (Xradia 520 Versa, Carl Zeiss)"
      },
      "@type": [
        "schema:CreativeWork"
      ],
      "schema:url": "http://www.opengis.net/def/nil/OGC/0/missing"
    }
  ],
  "ada:samplingUnitType": "Sub-volume (FIB-SEM serial-sectioning volume) > Phase (pore types) \u2014 the volume supports \"a three dimensional (3D) pore network model, which was further used to characterize the pore connectivity\" (p.1), with pores classified as coalification-related and mineral-related (p.1); the model \"only focuses on the coal sample #1\" (p.8)",
  "ada:analyticalMode": [
    "3D Tomography"
  ],
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "semFibsem",
      "schema:termCode": "semFibsem"
    }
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

ex:semFibsemTAPP-Liu2017 a schema1:Action,
        schema1:HowTo,
        prov:Plan,
        ada:TAPPDefinition,
        bios:LabProtocol ;
    schema1:actionProcess [ a schema1:HowTo ;
            schema1:name "FIB-SEM analytical workflow" ;
            schema1:step [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/semFibsemTAPP/protectiveCoatingDepositionDefault> ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "Small coal pillars (~2 mm diameter, 2 mm height) drilled orthogonal to bedding; polished with cross section polisher to remove ~1-2 µm oxide layer; no coating applied" ;
                    schema1:name "Sample preparation" ;
                    schema1:position 1 ;
                    ada:coarseMillingConditionsDefault "no value available: ada:coarseMillingConditionsDefault" ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/semFibsemTAPP/sliceThicknessDefault> ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "no value available: schema:description" ;
                    schema1:name "Ion milling" ;
                    schema1:position 3 ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:name "Data processing" ;
                    schema1:position 2 ] ] ;
    schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/semFibsemTAPP/segmentationMethodDefault> ;
    schema1:datePublished "no value available: schema:datePublished" ;
    schema1:description "semFibsemTAPP instance derived from Liu et al. 2017 | High-rank coal (Qinshui basin) | 3D Tomography (Carl Zeiss Crossbeam 540) (publication column of SEM_FIBSEM_TAPP_v47.csv)." ;
    schema1:instrument [ a schema1:SoftwareApplication ;
            schema1:additionalType <https://www.wikidata.org/entity/Q7397> ;
            schema1:name "Avizo 7 (3D digital core software); Multiple-point geostatistics for pore network model" ;
            ada:toolRole "dataReduction" ],
        <https://example.org/semFibsemTAPP-Liu2017/instrument/FIBSEM>,
        <https://example.org/semFibsemTAPP-Liu2017/instrument/SEM> ;
    schema1:location [ a schema1:Place ;
            schema1:name "China University of Mining and Technology, Xuzhou, China" ] ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:name "semFibsem" ;
            schema1:termCode "semFibsem" ] ;
    schema1:name "semFibsem protocol — Liu2017" ;
    schema1:relatedLink [ a schema1:CreativeWork ;
            schema1:linkRelationship "coupledTechnique" ;
            schema1:target [ schema1:name "X-ray CT (Xradia 520 Versa, Carl Zeiss)" ] ;
            schema1:url "http://www.opengis.net/def/nil/OGC/0/missing" ] ;
    ada:analyticalMode "3D Tomography" ;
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
    ada:reportedPropertyTemplate [ ada:defaultReportedProperties "pore connectivity (nominal)",
                "pore type (nominal)",
                "pore volume percent by pore class (vol%)",
                "pore width (nm)" ;
            ada:reportedPropertyColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "reportedProperty" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ;
            ada:reportedPropertyDeclaration "pore volume percent by pore class (vol%); pore width (nm); pore type (nominal); pore connectivity (nominal) — Pore volume percent by pore class (vol%: macropores, mesopores, micropores — \"Volume percent of pores of these high-rank coals are dominated by mesopores of approximately 10–50 nm in width\", p.1); pore width (nm); pore type and connectivity (nominal: coalification-related vs mineral-related, \"mesopore-dominated pore network\", p.1); the 3D pore-network model reports pore connectivity for coal sample #1 (p.8)" ] ;
    ada:samplingUnitSelectionCriteriaDefault "N — the paper states the scope of the model rather than a rule for siting the volume: it \"only focuses on the coal sample #1\" (p.8)" ;
    ada:samplingUnitType "Sub-volume (FIB-SEM serial-sectioning volume) > Phase (pore types) — the volume supports \"a three dimensional (3D) pore network model, which was further used to characterize the pore connectivity\" (p.1), with pores classified as coalification-related and mineral-related (p.1); the model \"only focuses on the coal sample #1\" (p.8)" ;
    ada:targetMaterialTemplate [ ada:defaultTargetMaterials "anthracite",
                "lean coal" ;
            ada:targetMaterialColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "targetMaterial" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ] .

<https://ada.astromat.org/metadata/parameter/semFibsemTAPP/protectiveCoatingDepositionDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "No coating applied; not sputtered with gold or other materials" ;
    schema1:name "Protective Coating Deposition" ;
    schema1:valueName "protectiveCoatingDepositionDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/semFibsemTAPP/segmentationMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Image denoising, binarization, and segmentation; 3D model established using Avizo 7 and Multiple-point geostatistics" ;
    schema1:name "Segmentation Method" ;
    schema1:valueName "segmentationMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/semFibsemTAPP/sliceThicknessDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 15 ;
    schema1:description "15 nm (single layer scanning thickness = 9.0 µm total / 600 slices)" ;
    schema1:name "Slice Thickness" ;
    schema1:valueName "sliceThicknessDefault" ;
    ada:dataType "number" ;
    ada:fieldScope "session" .

<https://example.org/semFibsemTAPP-Liu2017/instrument/FIBSEM> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "FIBSEM" ;
    schema1:hasPart <https://example.org/semFibsemTAPP-Liu2017/instrument/FIBSEM/part/Ion-Beam-Source> ;
    schema1:name "missing" .

<https://example.org/semFibsemTAPP-Liu2017/instrument/FIBSEM/part/Ion-Beam-Source> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "Ion Beam Source" ;
    schema1:name "missing" .

<https://example.org/semFibsemTAPP-Liu2017/instrument/SEM> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "SEM" ;
    schema1:description "missing" ;
    schema1:hasPart <https://example.org/semFibsemTAPP-Liu2017/instrument/SEM/part/BSE-Detector>,
        <https://example.org/semFibsemTAPP-Liu2017/instrument/SEM/part/Electron-Source>,
        <https://example.org/semFibsemTAPP-Liu2017/instrument/SEM/part/SE-Detector> ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "Zeiss" ] ;
    schema1:model [ a schema1:ProductModel ;
            schema1:name "Crossbeam 540" ] ;
    schema1:name "no value available: schema:name" ;
    ada:acceleratingVoltageDefault -9999 ;
    ada:mappingBeamCurrentDefault -9999 ;
    ada:workingDistanceDefault -9999 .

<https://example.org/semFibsemTAPP-Liu2017/instrument/SEM/part/BSE-Detector> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "BSE Detector" ;
    schema1:name "missing" .

<https://example.org/semFibsemTAPP-Liu2017/instrument/SEM/part/Electron-Source> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "Electron Source" ;
    schema1:description "missing" ;
    schema1:name "missing" .

<https://example.org/semFibsemTAPP-Liu2017/instrument/SEM/part/SE-Detector> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "SE Detector" ;
    schema1:name "missing" .


```


### semFibsemTAPP example Zhou2017
semFibsemTAPP instance derived from Zhou et al. 2017 | Coal (SC + HBC, Junggar Basin) | 3D Tomography (FEI Helios NanoLab 650).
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
  "@id": "ex:semFibsemTAPP-Zhou2017",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "semFibsem protocol — Zhou2017",
  "schema:description": "Stage tilt 52° between electron and ion columns; SEM range 20V–30kV and FIB range 500V–30kV (system specs); destriping filter xStripes.jar applied; deconvolves y-axis by y/sin(52°) for pixel scale correction",
  "ada:targetMaterialTemplate": {
    "ada:targetMaterialDeclaration": "subbituminous coal; high-volatile bituminous coal — Subbituminous coal (SC) and high-volatile bituminous coal (HBC), Xishanyao Formation, southern Junggar Basin, NW China",
    "ada:defaultTargetMaterials": [
      "subbituminous coal"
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
  "ada:samplingUnitSelectionCriteriaDefault": "Stated, but by procedure rather than by criterion — \"an area within the coal sample was selected for FIB-SEM tomography\" following a published procedure (p.3), and the volume's adequacy is then tested under \"evaluation of representative volumes\" (§2.3, p.4); no rule is given for where the area was placed",
  "schema:instrument": [
    {
      "schema:additionalType": [
        "SEM",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "schema:manufacturer": {
        "schema:name": "Unknown",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Helios NanoLab 650",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "schema:description": "N/A",
      "ada:acceleratingVoltageDefault": "2 kV (SEM imaging)",
      "ada:workingDistanceDefault": "4 mm",
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:hasPart": [
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "BSE Detector",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Zhou2017/instrument/SEM/part/BSE-Detector"
        },
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "Electron Source",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "schema:description": "missing",
          "@id": "ex:semFibsemTAPP-Zhou2017/instrument/SEM/part/Electron-Source"
        },
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "SE Detector",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Zhou2017/instrument/SEM/part/SE-Detector"
        }
      ],
      "schema:name": "no value available: schema:name",
      "ada:mappingBeamCurrentDefault": -9999,
      "@id": "ex:semFibsemTAPP-Zhou2017/instrument/SEM"
    },
    {
      "ada:toolRole": "dataReduction",
      "schema:name": "Fiji/ImageJ (StackReg/TurboReg for slice alignment; VolumeJ for volume rendering); Adobe Photoshop CS6 (image enhancement); FEI Avizo Fire 8.1.1 (pore volume reconstruction and segmentation)",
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
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:additionalType": [
        "FIBSEM",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "schema:name": "missing",
      "schema:hasPart": [
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "Ion Beam Source",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Zhou2017/instrument/FIBSEM/part/Ion-Beam-Source"
        }
      ],
      "@id": "ex:semFibsemTAPP-Zhou2017/instrument/FIBSEM"
    }
  ],
  "ada:reportedPropertyTemplate": {
    "ada:reportedPropertyDeclaration": "pore-space volume (voxels); pore diameter (nm); pore connectivity (nominal); pore type (nominal); throat size (nm); throat length (µm) — Pore-space volume as voxel counts (\"total voxel numbers of 28,944 and 83,866\", p.1); pore diameter (nm, with both samples predominantly showing closed-pore diameters of 10–50 nm, p.1); pore connectivity and pore type (nominal), from ~800 serial FIB slices at 14.8 × 14.8 nm pixel size (pp.3–4)",
    "ada:defaultReportedProperties": [
      "pore-space volume (voxels)",
      "pore diameter (nm)",
      "pore connectivity (nominal)",
      "pore type (nominal)",
      "throat size (nm)",
      "throat length (µm)"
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
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/semFibsemTAPP/imageRegistration3DDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "imageRegistration3DDefault",
      "schema:name": "3D Image Registration",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Fiji/ImageJ StackReg and TurboReg plugins used for slice realignment"
    },
    {
      "@id": "ada:parameter/semFibsemTAPP/segmentationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationMethodDefault",
      "schema:name": "Segmentation Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Semi-automatic porosity segmentation by grayscale thresholding; pore volume reconstruction using FEI Avizo Fire 8.1.1; connected component analysis for pore network extraction (PNE)"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "China University of Geosciences, Beijing, China"
  },
  "ada:samplingUnitType": "Sub-volume (FIB-SEM serial-sectioning volume) > Phase (pore types) — \"an area within the coal sample was selected for FIB-SEM tomography\" on \"cuboidal-shaped 0.5 × 1 × 1 cm3 coal samples\", and \"~800 SEM images of FIB slices were obtained\" at a \"pixel-size of 14.8 × 14.8 nm\" (pp.3–4)",
  "ada:analyticalMode": [
    "3D Tomography"
  ],
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:description": "Cuboidal samples (~0.5×1×1 cm) polished with dry emery paper and argon ion polishing; high-pressure freezing and freeze-drying; glued onto sample holder",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1,
        "ada:coarseMillingConditionsDefault": "no value available: ada:coarseMillingConditionsDefault"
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
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Ion milling",
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 3,
        "schema:description": "no value available: schema:description"
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "FIB-SEM analytical workflow"
  },
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "semFibsem",
      "schema:termCode": "semFibsem"
    }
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
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/SEM-FIBSEM/tapp/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ada": "https://ada.astromat.org/metadata/",
      "ex": "https://example.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "prov": "http://www.w3.org/ns/prov#"
    }
  ],
  "@id": "ex:semFibsemTAPP-Zhou2017",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "semFibsem protocol \u2014 Zhou2017",
  "schema:description": "Stage tilt 52\u00b0 between electron and ion columns; SEM range 20V\u201330kV and FIB range 500V\u201330kV (system specs); destriping filter xStripes.jar applied; deconvolves y-axis by y/sin(52\u00b0) for pixel scale correction",
  "ada:targetMaterialTemplate": {
    "ada:targetMaterialDeclaration": "subbituminous coal; high-volatile bituminous coal \u2014 Subbituminous coal (SC) and high-volatile bituminous coal (HBC), Xishanyao Formation, southern Junggar Basin, NW China",
    "ada:defaultTargetMaterials": [
      "subbituminous coal"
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
  "ada:samplingUnitSelectionCriteriaDefault": "Stated, but by procedure rather than by criterion \u2014 \"an area within the coal sample was selected for FIB-SEM tomography\" following a published procedure (p.3), and the volume's adequacy is then tested under \"evaluation of representative volumes\" (\u00a72.3, p.4); no rule is given for where the area was placed",
  "schema:instrument": [
    {
      "schema:additionalType": [
        "SEM",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "schema:manufacturer": {
        "schema:name": "Unknown",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Helios NanoLab 650",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "schema:description": "N/A",
      "ada:acceleratingVoltageDefault": "2 kV (SEM imaging)",
      "ada:workingDistanceDefault": "4 mm",
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:hasPart": [
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "BSE Detector",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Zhou2017/instrument/SEM/part/BSE-Detector"
        },
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "Electron Source",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "schema:description": "missing",
          "@id": "ex:semFibsemTAPP-Zhou2017/instrument/SEM/part/Electron-Source"
        },
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "SE Detector",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Zhou2017/instrument/SEM/part/SE-Detector"
        }
      ],
      "schema:name": "no value available: schema:name",
      "ada:mappingBeamCurrentDefault": -9999,
      "@id": "ex:semFibsemTAPP-Zhou2017/instrument/SEM"
    },
    {
      "ada:toolRole": "dataReduction",
      "schema:name": "Fiji/ImageJ (StackReg/TurboReg for slice alignment; VolumeJ for volume rendering); Adobe Photoshop CS6 (image enhancement); FEI Avizo Fire 8.1.1 (pore volume reconstruction and segmentation)",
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
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:additionalType": [
        "FIBSEM",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "schema:name": "missing",
      "schema:hasPart": [
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "Ion Beam Source",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Zhou2017/instrument/FIBSEM/part/Ion-Beam-Source"
        }
      ],
      "@id": "ex:semFibsemTAPP-Zhou2017/instrument/FIBSEM"
    }
  ],
  "ada:reportedPropertyTemplate": {
    "ada:reportedPropertyDeclaration": "pore-space volume (voxels); pore diameter (nm); pore connectivity (nominal); pore type (nominal); throat size (nm); throat length (\u00b5m) \u2014 Pore-space volume as voxel counts (\"total voxel numbers of 28,944 and 83,866\", p.1); pore diameter (nm, with both samples predominantly showing closed-pore diameters of 10\u201350 nm, p.1); pore connectivity and pore type (nominal), from ~800 serial FIB slices at 14.8 \u00d7 14.8 nm pixel size (pp.3\u20134)",
    "ada:defaultReportedProperties": [
      "pore-space volume (voxels)",
      "pore diameter (nm)",
      "pore connectivity (nominal)",
      "pore type (nominal)",
      "throat size (nm)",
      "throat length (\u00b5m)"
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
  "schema:additionalProperty": [
    {
      "@id": "ada:parameter/semFibsemTAPP/imageRegistration3DDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "imageRegistration3DDefault",
      "schema:name": "3D Image Registration",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Fiji/ImageJ StackReg and TurboReg plugins used for slice realignment"
    },
    {
      "@id": "ada:parameter/semFibsemTAPP/segmentationMethodDefault",
      "@type": [
        "schema:PropertyValueSpecification"
      ],
      "schema:valueName": "segmentationMethodDefault",
      "schema:name": "Segmentation Method",
      "ada:dataType": "string",
      "ada:fieldScope": "session",
      "schema:defaultValue": "Semi-automatic porosity segmentation by grayscale thresholding; pore volume reconstruction using FEI Avizo Fire 8.1.1; connected component analysis for pore network extraction (PNE)"
    }
  ],
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "China University of Geosciences, Beijing, China"
  },
  "ada:samplingUnitType": "Sub-volume (FIB-SEM serial-sectioning volume) > Phase (pore types) \u2014 \"an area within the coal sample was selected for FIB-SEM tomography\" on \"cuboidal-shaped 0.5 \u00d7 1 \u00d7 1 cm3 coal samples\", and \"~800 SEM images of FIB slices were obtained\" at a \"pixel-size of 14.8 \u00d7 14.8 nm\" (pp.3\u20134)",
  "ada:analyticalMode": [
    "3D Tomography"
  ],
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:description": "Cuboidal samples (~0.5\u00d71\u00d71 cm) polished with dry emery paper and argon ion polishing; high-pressure freezing and freeze-drying; glued onto sample holder",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1,
        "ada:coarseMillingConditionsDefault": "no value available: ada:coarseMillingConditionsDefault"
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
      },
      {
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:name": "Ion milling",
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 3,
        "schema:description": "no value available: schema:description"
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "FIB-SEM analytical workflow"
  },
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "semFibsem",
      "schema:termCode": "semFibsem"
    }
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

ex:semFibsemTAPP-Zhou2017 a schema1:Action,
        schema1:HowTo,
        prov:Plan,
        ada:TAPPDefinition,
        bios:LabProtocol ;
    schema1:actionProcess [ a schema1:HowTo ;
            schema1:name "FIB-SEM analytical workflow" ;
            schema1:step [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "Cuboidal samples (~0.5×1×1 cm) polished with dry emery paper and argon ion polishing; high-pressure freezing and freeze-drying; glued onto sample holder" ;
                    schema1:name "Sample preparation" ;
                    schema1:position 1 ;
                    ada:coarseMillingConditionsDefault "no value available: ada:coarseMillingConditionsDefault" ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "no value available: schema:description" ;
                    schema1:name "Ion milling" ;
                    schema1:position 3 ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:name "Data processing" ;
                    schema1:position 2 ] ] ;
    schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/semFibsemTAPP/imageRegistration3DDefault>,
        <https://ada.astromat.org/metadata/parameter/semFibsemTAPP/segmentationMethodDefault> ;
    schema1:datePublished "no value available: schema:datePublished" ;
    schema1:description "Stage tilt 52° between electron and ion columns; SEM range 20V–30kV and FIB range 500V–30kV (system specs); destriping filter xStripes.jar applied; deconvolves y-axis by y/sin(52°) for pixel scale correction" ;
    schema1:instrument [ a schema1:SoftwareApplication ;
            schema1:additionalType <https://www.wikidata.org/entity/Q7397> ;
            schema1:name "Fiji/ImageJ (StackReg/TurboReg for slice alignment; VolumeJ for volume rendering); Adobe Photoshop CS6 (image enhancement); FEI Avizo Fire 8.1.1 (pore volume reconstruction and segmentation)" ;
            ada:toolRole "dataReduction" ],
        <https://example.org/semFibsemTAPP-Zhou2017/instrument/FIBSEM>,
        <https://example.org/semFibsemTAPP-Zhou2017/instrument/SEM> ;
    schema1:location [ a schema1:Place ;
            schema1:name "China University of Geosciences, Beijing, China" ] ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:name "semFibsem" ;
            schema1:termCode "semFibsem" ] ;
    schema1:name "semFibsem protocol — Zhou2017" ;
    ada:analyticalMode "3D Tomography" ;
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
    ada:reportedPropertyTemplate [ ada:defaultReportedProperties "pore connectivity (nominal)",
                "pore diameter (nm)",
                "pore type (nominal)",
                "pore-space volume (voxels)",
                "throat length (µm)",
                "throat size (nm)" ;
            ada:reportedPropertyColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "reportedProperty" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ;
            ada:reportedPropertyDeclaration "pore-space volume (voxels); pore diameter (nm); pore connectivity (nominal); pore type (nominal); throat size (nm); throat length (µm) — Pore-space volume as voxel counts (\"total voxel numbers of 28,944 and 83,866\", p.1); pore diameter (nm, with both samples predominantly showing closed-pore diameters of 10–50 nm, p.1); pore connectivity and pore type (nominal), from ~800 serial FIB slices at 14.8 × 14.8 nm pixel size (pp.3–4)" ] ;
    ada:samplingUnitSelectionCriteriaDefault "Stated, but by procedure rather than by criterion — \"an area within the coal sample was selected for FIB-SEM tomography\" following a published procedure (p.3), and the volume's adequacy is then tested under \"evaluation of representative volumes\" (§2.3, p.4); no rule is given for where the area was placed" ;
    ada:samplingUnitType "Sub-volume (FIB-SEM serial-sectioning volume) > Phase (pore types) — \"an area within the coal sample was selected for FIB-SEM tomography\" on \"cuboidal-shaped 0.5 × 1 × 1 cm3 coal samples\", and \"~800 SEM images of FIB slices were obtained\" at a \"pixel-size of 14.8 × 14.8 nm\" (pp.3–4)" ;
    ada:targetMaterialTemplate [ ada:defaultTargetMaterials "subbituminous coal" ;
            ada:targetMaterialColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "targetMaterial" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ;
            ada:targetMaterialDeclaration "subbituminous coal; high-volatile bituminous coal — Subbituminous coal (SC) and high-volatile bituminous coal (HBC), Xishanyao Formation, southern Junggar Basin, NW China" ] .

<https://ada.astromat.org/metadata/parameter/semFibsemTAPP/imageRegistration3DDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Fiji/ImageJ StackReg and TurboReg plugins used for slice realignment" ;
    schema1:name "3D Image Registration" ;
    schema1:valueName "imageRegistration3DDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/semFibsemTAPP/segmentationMethodDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Semi-automatic porosity segmentation by grayscale thresholding; pore volume reconstruction using FEI Avizo Fire 8.1.1; connected component analysis for pore network extraction (PNE)" ;
    schema1:name "Segmentation Method" ;
    schema1:valueName "segmentationMethodDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://example.org/semFibsemTAPP-Zhou2017/instrument/FIBSEM> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "FIBSEM" ;
    schema1:hasPart <https://example.org/semFibsemTAPP-Zhou2017/instrument/FIBSEM/part/Ion-Beam-Source> ;
    schema1:name "missing" .

<https://example.org/semFibsemTAPP-Zhou2017/instrument/FIBSEM/part/Ion-Beam-Source> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "Ion Beam Source" ;
    schema1:name "missing" .

<https://example.org/semFibsemTAPP-Zhou2017/instrument/SEM> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "SEM" ;
    schema1:description "N/A" ;
    schema1:hasPart <https://example.org/semFibsemTAPP-Zhou2017/instrument/SEM/part/BSE-Detector>,
        <https://example.org/semFibsemTAPP-Zhou2017/instrument/SEM/part/Electron-Source>,
        <https://example.org/semFibsemTAPP-Zhou2017/instrument/SEM/part/SE-Detector> ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "Unknown" ] ;
    schema1:model [ a schema1:ProductModel ;
            schema1:name "Helios NanoLab 650" ] ;
    schema1:name "no value available: schema:name" ;
    ada:acceleratingVoltageDefault "2 kV (SEM imaging)" ;
    ada:mappingBeamCurrentDefault -9999 ;
    ada:workingDistanceDefault "4 mm" .

<https://example.org/semFibsemTAPP-Zhou2017/instrument/SEM/part/BSE-Detector> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "BSE Detector" ;
    schema1:name "missing" .

<https://example.org/semFibsemTAPP-Zhou2017/instrument/SEM/part/Electron-Source> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "Electron Source" ;
    schema1:description "missing" ;
    schema1:name "missing" .

<https://example.org/semFibsemTAPP-Zhou2017/instrument/SEM/part/SE-Detector> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "SE Detector" ;
    schema1:name "missing" .


```


### semFibsemTAPP example Zega2025
semFibsemTAPP instance derived from Zega et al. 2025 | Bennu asteroid particles (OSIRIS-REx) | TEM Sample Preparation (Helios G3, U Arizona).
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
  "@id": "ex:semFibsemTAPP-Zega2025",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "semFibsem protocol — Zega2025",
  "schema:description": "Sections thinned to electron transparency; BSE/SE images acquired before and after sectioning; methods follow refs. 72-75",
  "ada:targetMaterialTemplate": {
    "ada:defaultTargetMaterials": [
      "fine-grained matrix"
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
  "ada:samplingUnitSelectionCriteriaDefault": "Position within the particle — \"All sections were extracted from varied regions of matrix within the particles\" (p.9)",
  "schema:instrument": [
    {
      "schema:additionalType": [
        "SEM",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "schema:manufacturer": {
        "schema:name": "Unknown",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Helios G3",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "schema:hasPart": [
        {
          "schema:additionalType": [
            "Electron Source",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:description": "Field emission gun (FEG) — subtype not specified",
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Zega2025/instrument/SEM/part/Electron-Source"
        },
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "BSE Detector",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Zega2025/instrument/SEM/part/BSE-Detector"
        },
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "SE Detector",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Zega2025/instrument/SEM/part/SE-Detector"
        }
      ],
      "schema:description": "N/A",
      "ada:acceleratingVoltageDefault": "30 keV (FIB milling and thinning)",
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "ada:mappingBeamCurrentDefault": -9999,
      "ada:workingDistanceDefault": -9999,
      "@id": "ex:semFibsemTAPP-Zega2025/instrument/SEM"
    },
    {
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:additionalType": [
        "FIBSEM",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "schema:name": "missing",
      "schema:hasPart": [
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "Ion Beam Source",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Zega2025/instrument/FIBSEM/part/Ion-Beam-Source"
        }
      ],
      "@id": "ex:semFibsemTAPP-Zega2025/instrument/FIBSEM"
    }
  ],
  "ada:reportedPropertyTemplate": {
    "ada:reportedPropertyDeclaration": "electron-transparent section (nominal); section thickness (nm) — Electron-transparent sections ~100 nm thick (\"final thinning at 5 kV until the sections were ~100 nm thick\", p.10) — the reported product is the section itself and its location within the particle (nominal)",
    "ada:defaultReportedProperties": [
      "electron-transparent section (nominal)",
      "section thickness (nm)"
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
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:additionalProperty": [
          {
            "@id": "ada:parameter/semFibsemTAPP/protectiveCoatingDepositionDefault",
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:valueName": "protectiveCoatingDepositionDefault",
            "schema:name": "Protective Coating Deposition",
            "ada:dataType": "string",
            "ada:fieldScope": "session",
            "schema:defaultValue": "12-µm wide × 4-µm tall carbon capping layer deposited on matrix areas"
          }
        ],
        "ada:coarseMillingConditionsDefault": "Standard stair step; 30 keV, currents 2.5 to 0.8 nA",
        "schema:description": "Sections extracted from fine-grained matrix areas in polished sections; BSE and SE images acquired before and after sectioning",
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
        "schema:position": 2,
        "schema:additionalProperty": []
      },
      {
        "schema:name": "Ion milling",
        "schema:additionalProperty": [
          {
            "@id": "ada:parameter/semFibsemTAPP/liftOutMethod",
            "@type": [
              "schema:PropertyValue"
            ],
            "schema:propertyID": [
              {
                "@id": "ada:parameter/semFibsemTAPP/liftOutMethod"
              }
            ],
            "schema:name": "Lift-out Method",
            "schema:value": "In-situ lift-out (standard stair step)"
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
        "schema:position": 3,
        "schema:description": "no value available: schema:description"
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "FIB-SEM analytical workflow"
  },
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "K-ALFAA (Kuiper-Arizona Laboratory for Astromaterials Analysis), University of Arizona"
  },
  "schema:relatedLink": [
    {
      "schema:linkRelationship": "coupledTechnique",
      "schema:target": {
        "schema:name": "TEM analysis (HF5000 STEM, U Arizona); BSE/SE Imaging (Hitachi S-4800, U Arizona)"
      },
      "@type": [
        "schema:CreativeWork"
      ],
      "schema:url": "http://www.opengis.net/def/nil/OGC/0/missing"
    }
  ],
  "ada:samplingUnitType": "Grain (Bennu particle) > Sub-volume (FIB section) — \"All sections were extracted from varied regions of matrix within the particles\" (p.9)",
  "ada:analyticalMode": [
    "TEM Sample Preparation"
  ],
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "semFibsem",
      "schema:termCode": "semFibsem"
    }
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
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/SEM-FIBSEM/tapp/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ada": "https://ada.astromat.org/metadata/",
      "ex": "https://example.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "prov": "http://www.w3.org/ns/prov#"
    }
  ],
  "@id": "ex:semFibsemTAPP-Zega2025",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "semFibsem protocol \u2014 Zega2025",
  "schema:description": "Sections thinned to electron transparency; BSE/SE images acquired before and after sectioning; methods follow refs. 72-75",
  "ada:targetMaterialTemplate": {
    "ada:defaultTargetMaterials": [
      "fine-grained matrix"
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
  "ada:samplingUnitSelectionCriteriaDefault": "Position within the particle \u2014 \"All sections were extracted from varied regions of matrix within the particles\" (p.9)",
  "schema:instrument": [
    {
      "schema:additionalType": [
        "SEM",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "schema:manufacturer": {
        "schema:name": "Unknown",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Helios G3",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "schema:hasPart": [
        {
          "schema:additionalType": [
            "Electron Source",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:description": "Field emission gun (FEG) \u2014 subtype not specified",
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Zega2025/instrument/SEM/part/Electron-Source"
        },
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "BSE Detector",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Zega2025/instrument/SEM/part/BSE-Detector"
        },
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "SE Detector",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Zega2025/instrument/SEM/part/SE-Detector"
        }
      ],
      "schema:description": "N/A",
      "ada:acceleratingVoltageDefault": "30 keV (FIB milling and thinning)",
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "ada:mappingBeamCurrentDefault": -9999,
      "ada:workingDistanceDefault": -9999,
      "@id": "ex:semFibsemTAPP-Zega2025/instrument/SEM"
    },
    {
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:additionalType": [
        "FIBSEM",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "schema:name": "missing",
      "schema:hasPart": [
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "Ion Beam Source",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Zega2025/instrument/FIBSEM/part/Ion-Beam-Source"
        }
      ],
      "@id": "ex:semFibsemTAPP-Zega2025/instrument/FIBSEM"
    }
  ],
  "ada:reportedPropertyTemplate": {
    "ada:reportedPropertyDeclaration": "electron-transparent section (nominal); section thickness (nm) \u2014 Electron-transparent sections ~100 nm thick (\"final thinning at 5 kV until the sections were ~100 nm thick\", p.10) \u2014 the reported product is the section itself and its location within the particle (nominal)",
    "ada:defaultReportedProperties": [
      "electron-transparent section (nominal)",
      "section thickness (nm)"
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
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:additionalProperty": [
          {
            "@id": "ada:parameter/semFibsemTAPP/protectiveCoatingDepositionDefault",
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:valueName": "protectiveCoatingDepositionDefault",
            "schema:name": "Protective Coating Deposition",
            "ada:dataType": "string",
            "ada:fieldScope": "session",
            "schema:defaultValue": "12-\u00b5m wide \u00d7 4-\u00b5m tall carbon capping layer deposited on matrix areas"
          }
        ],
        "ada:coarseMillingConditionsDefault": "Standard stair step; 30 keV, currents 2.5 to 0.8 nA",
        "schema:description": "Sections extracted from fine-grained matrix areas in polished sections; BSE and SE images acquired before and after sectioning",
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
        "schema:position": 2,
        "schema:additionalProperty": []
      },
      {
        "schema:name": "Ion milling",
        "schema:additionalProperty": [
          {
            "@id": "ada:parameter/semFibsemTAPP/liftOutMethod",
            "@type": [
              "schema:PropertyValue"
            ],
            "schema:propertyID": [
              {
                "@id": "ada:parameter/semFibsemTAPP/liftOutMethod"
              }
            ],
            "schema:name": "Lift-out Method",
            "schema:value": "In-situ lift-out (standard stair step)"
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
        "schema:position": 3,
        "schema:description": "no value available: schema:description"
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "FIB-SEM analytical workflow"
  },
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "K-ALFAA (Kuiper-Arizona Laboratory for Astromaterials Analysis), University of Arizona"
  },
  "schema:relatedLink": [
    {
      "schema:linkRelationship": "coupledTechnique",
      "schema:target": {
        "schema:name": "TEM analysis (HF5000 STEM, U Arizona); BSE/SE Imaging (Hitachi S-4800, U Arizona)"
      },
      "@type": [
        "schema:CreativeWork"
      ],
      "schema:url": "http://www.opengis.net/def/nil/OGC/0/missing"
    }
  ],
  "ada:samplingUnitType": "Grain (Bennu particle) > Sub-volume (FIB section) \u2014 \"All sections were extracted from varied regions of matrix within the particles\" (p.9)",
  "ada:analyticalMode": [
    "TEM Sample Preparation"
  ],
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "semFibsem",
      "schema:termCode": "semFibsem"
    }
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

ex:semFibsemTAPP-Zega2025 a schema1:Action,
        schema1:HowTo,
        prov:Plan,
        ada:TAPPDefinition,
        bios:LabProtocol ;
    schema1:actionProcess [ a schema1:HowTo ;
            schema1:name "FIB-SEM analytical workflow" ;
            schema1:step [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/semFibsemTAPP/liftOutMethod> ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "no value available: schema:description" ;
                    schema1:name "Ion milling" ;
                    schema1:position 3 ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/semFibsemTAPP/protectiveCoatingDepositionDefault> ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "Sections extracted from fine-grained matrix areas in polished sections; BSE and SE images acquired before and after sectioning" ;
                    schema1:name "Sample preparation" ;
                    schema1:position 1 ;
                    ada:coarseMillingConditionsDefault "Standard stair step; 30 keV, currents 2.5 to 0.8 nA" ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:name "Data processing" ;
                    schema1:position 2 ] ] ;
    schema1:datePublished "no value available: schema:datePublished" ;
    schema1:description "Sections thinned to electron transparency; BSE/SE images acquired before and after sectioning; methods follow refs. 72-75" ;
    schema1:instrument <https://example.org/semFibsemTAPP-Zega2025/instrument/FIBSEM>,
        <https://example.org/semFibsemTAPP-Zega2025/instrument/SEM> ;
    schema1:location [ a schema1:Place ;
            schema1:name "K-ALFAA (Kuiper-Arizona Laboratory for Astromaterials Analysis), University of Arizona" ] ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:name "semFibsem" ;
            schema1:termCode "semFibsem" ] ;
    schema1:name "semFibsem protocol — Zega2025" ;
    schema1:relatedLink [ a schema1:CreativeWork ;
            schema1:linkRelationship "coupledTechnique" ;
            schema1:target [ schema1:name "TEM analysis (HF5000 STEM, U Arizona); BSE/SE Imaging (Hitachi S-4800, U Arizona)" ] ;
            schema1:url "http://www.opengis.net/def/nil/OGC/0/missing" ] ;
    ada:analyticalMode "TEM Sample Preparation" ;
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
    ada:reportedPropertyTemplate [ ada:defaultReportedProperties "electron-transparent section (nominal)",
                "section thickness (nm)" ;
            ada:reportedPropertyColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "reportedProperty" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ;
            ada:reportedPropertyDeclaration "electron-transparent section (nominal); section thickness (nm) — Electron-transparent sections ~100 nm thick (\"final thinning at 5 kV until the sections were ~100 nm thick\", p.10) — the reported product is the section itself and its location within the particle (nominal)" ] ;
    ada:samplingUnitSelectionCriteriaDefault "Position within the particle — \"All sections were extracted from varied regions of matrix within the particles\" (p.9)" ;
    ada:samplingUnitType "Grain (Bennu particle) > Sub-volume (FIB section) — \"All sections were extracted from varied regions of matrix within the particles\" (p.9)" ;
    ada:targetMaterialTemplate [ ada:defaultTargetMaterials "fine-grained matrix" ;
            ada:targetMaterialColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "targetMaterial" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ] .

<https://ada.astromat.org/metadata/parameter/semFibsemTAPP/protectiveCoatingDepositionDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "12-µm wide × 4-µm tall carbon capping layer deposited on matrix areas" ;
    schema1:name "Protective Coating Deposition" ;
    schema1:valueName "protectiveCoatingDepositionDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://example.org/semFibsemTAPP-Zega2025/instrument/FIBSEM> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "FIBSEM" ;
    schema1:hasPart <https://example.org/semFibsemTAPP-Zega2025/instrument/FIBSEM/part/Ion-Beam-Source> ;
    schema1:name "missing" .

<https://example.org/semFibsemTAPP-Zega2025/instrument/FIBSEM/part/Ion-Beam-Source> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "Ion Beam Source" ;
    schema1:name "missing" .

<https://example.org/semFibsemTAPP-Zega2025/instrument/SEM> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "SEM" ;
    schema1:description "N/A" ;
    schema1:hasPart <https://example.org/semFibsemTAPP-Zega2025/instrument/SEM/part/BSE-Detector>,
        <https://example.org/semFibsemTAPP-Zega2025/instrument/SEM/part/Electron-Source>,
        <https://example.org/semFibsemTAPP-Zega2025/instrument/SEM/part/SE-Detector> ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "Unknown" ] ;
    schema1:model [ a schema1:ProductModel ;
            schema1:name "Helios G3" ] ;
    schema1:name "no value available: schema:name" ;
    ada:acceleratingVoltageDefault "30 keV (FIB milling and thinning)" ;
    ada:mappingBeamCurrentDefault -9999 ;
    ada:workingDistanceDefault -9999 .

<https://example.org/semFibsemTAPP-Zega2025/instrument/SEM/part/BSE-Detector> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "BSE Detector" ;
    schema1:name "missing" .

<https://example.org/semFibsemTAPP-Zega2025/instrument/SEM/part/Electron-Source> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "Electron Source" ;
    schema1:description "Field emission gun (FEG) — subtype not specified" ;
    schema1:name "missing" .

<https://example.org/semFibsemTAPP-Zega2025/instrument/SEM/part/SE-Detector> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "SE Detector" ;
    schema1:name "missing" .

<https://ada.astromat.org/metadata/parameter/semFibsemTAPP/liftOutMethod> a schema1:PropertyValue ;
    schema1:name "Lift-out Method" ;
    schema1:propertyID <https://ada.astromat.org/metadata/parameter/semFibsemTAPP/liftOutMethod> ;
    schema1:value "In-situ lift-out (standard stair step)" .


```


### semFibsemTAPP example Zega2025-2
semFibsemTAPP instance derived from Zega et al. 2025 | Bennu asteroid particles (OSIRIS-REx) | TEM Sample Preparation (Helios G4 UX, UC Berkeley).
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
  "@id": "ex:semFibsemTAPP-Zega2025-2",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "semFibsem protocol — Zega2025-2",
  "schema:description": "Thicker sections (<100 nm) for TEM; sections up to 600 nm for Fe-L XANES and tomography",
  "ada:targetMaterialTemplate": {
    "ada:defaultTargetMaterials": [
      "Bennu particles"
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
  "ada:samplingUnitSelectionCriteriaDefault": "N — the passage states only how particles were mounted, \"Bennu particles were placed on PELCO carbon conductive tabs\" (p.9), and no rule for choosing where to cut",
  "schema:instrument": [
    {
      "schema:additionalType": [
        "SEM",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "schema:manufacturer": {
        "schema:name": "Unknown",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Helios G4 UX",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "schema:hasPart": [
        {
          "schema:additionalType": [
            "Electron Source",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:description": "Field emission gun (FEG) — subtype not specified",
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Zega2025-2/instrument/SEM/part/Electron-Source"
        },
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "BSE Detector",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Zega2025-2/instrument/SEM/part/BSE-Detector"
        },
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "SE Detector",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Zega2025-2/instrument/SEM/part/SE-Detector"
        }
      ],
      "schema:description": "N/A",
      "ada:acceleratingVoltageDefault": "16 to 30 keV (coarse milling); down to 1 keV (polishing)",
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "ada:mappingBeamCurrentDefault": -9999,
      "ada:workingDistanceDefault": -9999,
      "@id": "ex:semFibsemTAPP-Zega2025-2/instrument/SEM"
    },
    {
      "schema:additionalType": [
        "FIBSEM",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "schema:hasPart": [
        {
          "schema:additionalType": [
            "Ion Beam Source",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "N/A",
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "@id": "ex:semFibsemTAPP-Zega2025-2/instrument/FIBSEM/part/Ion-Beam-Source"
        }
      ],
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "@id": "ex:semFibsemTAPP-Zega2025-2/instrument/FIBSEM"
    }
  ],
  "ada:reportedPropertyTemplate": {
    "ada:reportedPropertyDeclaration": "electron-transparent section (nominal) — Electron-transparent sections for TEM analysis — the reported product is the section and its provenance (nominal); no measured variable is reported by this procedure (p.9)",
    "ada:defaultReportedProperties": [
      "electron-transparent section (nominal)"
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
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "ada:coarseMillingConditionsDefault": "Ga+ ion beam at 16–30 keV (coarse milling)",
        "schema:description": "Particles placed on PELCO carbon conductive tabs on Al SEM round; no protective coating stated",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1,
        "schema:additionalProperty": []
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
        "schema:position": 2,
        "schema:additionalProperty": []
      },
      {
        "schema:name": "Ion milling",
        "schema:additionalProperty": [
          {
            "@id": "ada:parameter/semFibsemTAPP/finePolishingConditionsDefault",
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:valueName": "finePolishingConditionsDefault",
            "schema:name": "Fine Polishing Conditions",
            "ada:dataType": "string",
            "ada:fieldScope": "session",
            "schema:defaultValue": "Various voltages down to 1 keV (polishing)"
          },
          {
            "@id": "ada:parameter/semFibsemTAPP/foilThicknessDefault",
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:valueName": "foilThicknessDefault",
            "schema:name": "Foil Thickness",
            "ada:dataType": "number",
            "ada:fieldScope": "session",
            "schema:defaultValue": 100,
            "schema:description": "<100 to 600 nm (variable, depending on targeted experiment)"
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
        "schema:position": 3,
        "schema:description": "no value available: schema:description"
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "FIB-SEM analytical workflow"
  },
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "Molecular Foundry, Lawrence Berkeley National Laboratory (UC Berkeley)"
  },
  "schema:relatedLink": [
    {
      "schema:linkRelationship": "coupledTechnique",
      "schema:target": {
        "schema:name": "Synchrotron XANES (ALS, Berkeley); TEM analysis"
      },
      "@type": [
        "schema:CreativeWork"
      ],
      "schema:url": "http://www.opengis.net/def/nil/OGC/0/missing"
    }
  ],
  "ada:samplingUnitType": "Grain (Bennu particle) > Sub-volume (FIB section) — \"Bennu particles were placed on PELCO carbon conductive tabs\" for extraction (p.9)",
  "ada:analyticalMode": [
    "TEM Sample Preparation"
  ],
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "semFibsem",
      "schema:termCode": "semFibsem"
    }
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
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/SEM-FIBSEM/tapp/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ada": "https://ada.astromat.org/metadata/",
      "ex": "https://example.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "prov": "http://www.w3.org/ns/prov#"
    }
  ],
  "@id": "ex:semFibsemTAPP-Zega2025-2",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "semFibsem protocol \u2014 Zega2025-2",
  "schema:description": "Thicker sections (<100 nm) for TEM; sections up to 600 nm for Fe-L XANES and tomography",
  "ada:targetMaterialTemplate": {
    "ada:defaultTargetMaterials": [
      "Bennu particles"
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
  "ada:samplingUnitSelectionCriteriaDefault": "N \u2014 the passage states only how particles were mounted, \"Bennu particles were placed on PELCO carbon conductive tabs\" (p.9), and no rule for choosing where to cut",
  "schema:instrument": [
    {
      "schema:additionalType": [
        "SEM",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "schema:manufacturer": {
        "schema:name": "Unknown",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Helios G4 UX",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "schema:hasPart": [
        {
          "schema:additionalType": [
            "Electron Source",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:description": "Field emission gun (FEG) \u2014 subtype not specified",
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Zega2025-2/instrument/SEM/part/Electron-Source"
        },
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "BSE Detector",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Zega2025-2/instrument/SEM/part/BSE-Detector"
        },
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "SE Detector",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Zega2025-2/instrument/SEM/part/SE-Detector"
        }
      ],
      "schema:description": "N/A",
      "ada:acceleratingVoltageDefault": "16 to 30 keV (coarse milling); down to 1 keV (polishing)",
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "ada:mappingBeamCurrentDefault": -9999,
      "ada:workingDistanceDefault": -9999,
      "@id": "ex:semFibsemTAPP-Zega2025-2/instrument/SEM"
    },
    {
      "schema:additionalType": [
        "FIBSEM",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "schema:hasPart": [
        {
          "schema:additionalType": [
            "Ion Beam Source",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "N/A",
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "@id": "ex:semFibsemTAPP-Zega2025-2/instrument/FIBSEM/part/Ion-Beam-Source"
        }
      ],
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "@id": "ex:semFibsemTAPP-Zega2025-2/instrument/FIBSEM"
    }
  ],
  "ada:reportedPropertyTemplate": {
    "ada:reportedPropertyDeclaration": "electron-transparent section (nominal) \u2014 Electron-transparent sections for TEM analysis \u2014 the reported product is the section and its provenance (nominal); no measured variable is reported by this procedure (p.9)",
    "ada:defaultReportedProperties": [
      "electron-transparent section (nominal)"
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
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "ada:coarseMillingConditionsDefault": "Ga+ ion beam at 16\u201330 keV (coarse milling)",
        "schema:description": "Particles placed on PELCO carbon conductive tabs on Al SEM round; no protective coating stated",
        "@type": [
          "schema:Action",
          "schema:HowToStep"
        ],
        "schema:additionalType": [
          {
            "@id": "bios:LabProcess"
          }
        ],
        "schema:position": 1,
        "schema:additionalProperty": []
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
        "schema:position": 2,
        "schema:additionalProperty": []
      },
      {
        "schema:name": "Ion milling",
        "schema:additionalProperty": [
          {
            "@id": "ada:parameter/semFibsemTAPP/finePolishingConditionsDefault",
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:valueName": "finePolishingConditionsDefault",
            "schema:name": "Fine Polishing Conditions",
            "ada:dataType": "string",
            "ada:fieldScope": "session",
            "schema:defaultValue": "Various voltages down to 1 keV (polishing)"
          },
          {
            "@id": "ada:parameter/semFibsemTAPP/foilThicknessDefault",
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:valueName": "foilThicknessDefault",
            "schema:name": "Foil Thickness",
            "ada:dataType": "number",
            "ada:fieldScope": "session",
            "schema:defaultValue": 100,
            "schema:description": "<100 to 600 nm (variable, depending on targeted experiment)"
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
        "schema:position": 3,
        "schema:description": "no value available: schema:description"
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "FIB-SEM analytical workflow"
  },
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "Molecular Foundry, Lawrence Berkeley National Laboratory (UC Berkeley)"
  },
  "schema:relatedLink": [
    {
      "schema:linkRelationship": "coupledTechnique",
      "schema:target": {
        "schema:name": "Synchrotron XANES (ALS, Berkeley); TEM analysis"
      },
      "@type": [
        "schema:CreativeWork"
      ],
      "schema:url": "http://www.opengis.net/def/nil/OGC/0/missing"
    }
  ],
  "ada:samplingUnitType": "Grain (Bennu particle) > Sub-volume (FIB section) \u2014 \"Bennu particles were placed on PELCO carbon conductive tabs\" for extraction (p.9)",
  "ada:analyticalMode": [
    "TEM Sample Preparation"
  ],
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "semFibsem",
      "schema:termCode": "semFibsem"
    }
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

ex:semFibsemTAPP-Zega2025-2 a schema1:Action,
        schema1:HowTo,
        prov:Plan,
        ada:TAPPDefinition,
        bios:LabProtocol ;
    schema1:actionProcess [ a schema1:HowTo ;
            schema1:name "FIB-SEM analytical workflow" ;
            schema1:step [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/semFibsemTAPP/finePolishingConditionsDefault>,
                        <https://ada.astromat.org/metadata/parameter/semFibsemTAPP/foilThicknessDefault> ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "no value available: schema:description" ;
                    schema1:name "Ion milling" ;
                    schema1:position 3 ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "Particles placed on PELCO carbon conductive tabs on Al SEM round; no protective coating stated" ;
                    schema1:name "Sample preparation" ;
                    schema1:position 1 ;
                    ada:coarseMillingConditionsDefault "Ga+ ion beam at 16–30 keV (coarse milling)" ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:name "Data processing" ;
                    schema1:position 2 ] ] ;
    schema1:datePublished "no value available: schema:datePublished" ;
    schema1:description "Thicker sections (<100 nm) for TEM; sections up to 600 nm for Fe-L XANES and tomography" ;
    schema1:instrument <https://example.org/semFibsemTAPP-Zega2025-2/instrument/FIBSEM>,
        <https://example.org/semFibsemTAPP-Zega2025-2/instrument/SEM> ;
    schema1:location [ a schema1:Place ;
            schema1:name "Molecular Foundry, Lawrence Berkeley National Laboratory (UC Berkeley)" ] ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:name "semFibsem" ;
            schema1:termCode "semFibsem" ] ;
    schema1:name "semFibsem protocol — Zega2025-2" ;
    schema1:relatedLink [ a schema1:CreativeWork ;
            schema1:linkRelationship "coupledTechnique" ;
            schema1:target [ schema1:name "Synchrotron XANES (ALS, Berkeley); TEM analysis" ] ;
            schema1:url "http://www.opengis.net/def/nil/OGC/0/missing" ] ;
    ada:analyticalMode "TEM Sample Preparation" ;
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
    ada:reportedPropertyTemplate [ ada:defaultReportedProperties "electron-transparent section (nominal)" ;
            ada:reportedPropertyColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "reportedProperty" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ;
            ada:reportedPropertyDeclaration "electron-transparent section (nominal) — Electron-transparent sections for TEM analysis — the reported product is the section and its provenance (nominal); no measured variable is reported by this procedure (p.9)" ] ;
    ada:samplingUnitSelectionCriteriaDefault "N — the passage states only how particles were mounted, \"Bennu particles were placed on PELCO carbon conductive tabs\" (p.9), and no rule for choosing where to cut" ;
    ada:samplingUnitType "Grain (Bennu particle) > Sub-volume (FIB section) — \"Bennu particles were placed on PELCO carbon conductive tabs\" for extraction (p.9)" ;
    ada:targetMaterialTemplate [ ada:defaultTargetMaterials "Bennu particles" ;
            ada:targetMaterialColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "targetMaterial" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ] .

<https://ada.astromat.org/metadata/parameter/semFibsemTAPP/finePolishingConditionsDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Various voltages down to 1 keV (polishing)" ;
    schema1:name "Fine Polishing Conditions" ;
    schema1:valueName "finePolishingConditionsDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/semFibsemTAPP/foilThicknessDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 100 ;
    schema1:description "<100 to 600 nm (variable, depending on targeted experiment)" ;
    schema1:name "Foil Thickness" ;
    schema1:valueName "foilThicknessDefault" ;
    ada:dataType "number" ;
    ada:fieldScope "session" .

<https://example.org/semFibsemTAPP-Zega2025-2/instrument/FIBSEM> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "FIBSEM" ;
    schema1:hasPart <https://example.org/semFibsemTAPP-Zega2025-2/instrument/FIBSEM/part/Ion-Beam-Source> ;
    schema1:name "no value available: schema:name" .

<https://example.org/semFibsemTAPP-Zega2025-2/instrument/FIBSEM/part/Ion-Beam-Source> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "Ion Beam Source" ;
    schema1:name "N/A" .

<https://example.org/semFibsemTAPP-Zega2025-2/instrument/SEM> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "SEM" ;
    schema1:description "N/A" ;
    schema1:hasPart <https://example.org/semFibsemTAPP-Zega2025-2/instrument/SEM/part/BSE-Detector>,
        <https://example.org/semFibsemTAPP-Zega2025-2/instrument/SEM/part/Electron-Source>,
        <https://example.org/semFibsemTAPP-Zega2025-2/instrument/SEM/part/SE-Detector> ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "Unknown" ] ;
    schema1:model [ a schema1:ProductModel ;
            schema1:name "Helios G4 UX" ] ;
    schema1:name "no value available: schema:name" ;
    ada:acceleratingVoltageDefault "16 to 30 keV (coarse milling); down to 1 keV (polishing)" ;
    ada:mappingBeamCurrentDefault -9999 ;
    ada:workingDistanceDefault -9999 .

<https://example.org/semFibsemTAPP-Zega2025-2/instrument/SEM/part/BSE-Detector> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "BSE Detector" ;
    schema1:name "missing" .

<https://example.org/semFibsemTAPP-Zega2025-2/instrument/SEM/part/Electron-Source> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "Electron Source" ;
    schema1:description "Field emission gun (FEG) — subtype not specified" ;
    schema1:name "missing" .

<https://example.org/semFibsemTAPP-Zega2025-2/instrument/SEM/part/SE-Detector> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "SE Detector" ;
    schema1:name "missing" .


```


### semFibsemTAPP example Zega2025-3
semFibsemTAPP instance derived from Zega et al. 2025 | Bennu asteroid particles (OSIRIS-REx) | TEM Sample Preparation (Quanta3D600, NASA JSC).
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
  "@id": "ex:semFibsemTAPP-Zega2025-3",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "semFibsem protocol — Zega2025-3",
  "schema:description": "Multi-step milling: e-beam C deposition then FIB C capping, 30 kV → 16 kV → 5 kV; Pt weld to Cu half grids",
  "ada:targetMaterialTemplate": {
    "ada:defaultTargetMaterials": [
      "Bennu particles"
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
  "ada:samplingUnitSelectionCriteriaDefault": "N — the passage states only that \"FIB sections were prepared from particles dispersed on conductive carbon dots on Al SEM pin mounts\" (p.10), and no rule for choosing where to cut",
  "schema:instrument": [
    {
      "schema:additionalType": [
        "SEM",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "schema:manufacturer": {
        "schema:name": "Unknown",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Quanta 3D 600",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "schema:hasPart": [
        {
          "schema:additionalType": [
            "Electron Source",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:description": "Field emission gun (FEG) — subtype not specified",
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Zega2025-3/instrument/SEM/part/Electron-Source"
        },
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "BSE Detector",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Zega2025-3/instrument/SEM/part/BSE-Detector"
        },
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "SE Detector",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Zega2025-3/instrument/SEM/part/SE-Detector"
        }
      ],
      "schema:description": "N/A",
      "ada:acceleratingVoltageDefault": "30 kV (initial milling); 16 kV (intermediate); 5 kV (final thinning)",
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "ada:mappingBeamCurrentDefault": -9999,
      "ada:workingDistanceDefault": -9999,
      "@id": "ex:semFibsemTAPP-Zega2025-3/instrument/SEM"
    },
    {
      "schema:additionalType": [
        "FIBSEM",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "schema:hasPart": [
        {
          "schema:additionalType": [
            "Ion Beam Source",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "N/A",
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "@id": "ex:semFibsemTAPP-Zega2025-3/instrument/FIBSEM/part/Ion-Beam-Source"
        }
      ],
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "@id": "ex:semFibsemTAPP-Zega2025-3/instrument/FIBSEM"
    }
  ],
  "ada:reportedPropertyTemplate": {
    "ada:reportedPropertyDeclaration": "electron-transparent section (nominal) — Electron-transparent sections for TEM analysis — the reported product is the section and its provenance (nominal); no measured variable is reported by this procedure (p.10)",
    "ada:defaultReportedProperties": [
      "electron-transparent section (nominal)"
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
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:additionalProperty": [
          {
            "@id": "ada:parameter/semFibsemTAPP/protectiveCoatingDepositionDefault",
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:valueName": "protectiveCoatingDepositionDefault",
            "schema:name": "Protective Coating Deposition",
            "ada:dataType": "string",
            "ada:fieldScope": "session",
            "schema:defaultValue": "Electron-beam deposited carbon (~0.5–1 µm); followed by ion beam-deposited carbon (~2–3 µm capping layer)"
          }
        ],
        "ada:coarseMillingConditionsDefault": "Ga+ ion beam at 30 kV (initial milling); 16 kV (intermediate)",
        "schema:description": "Particles dispersed on conductive carbon dots on Al SEM pin mounts",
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
        "schema:position": 2,
        "schema:additionalProperty": []
      },
      {
        "schema:name": "Ion milling",
        "schema:additionalProperty": [
          {
            "@id": "ada:parameter/semFibsemTAPP/finePolishingConditionsDefault",
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:valueName": "finePolishingConditionsDefault",
            "schema:name": "Fine Polishing Conditions",
            "ada:dataType": "string",
            "ada:fieldScope": "session",
            "schema:defaultValue": "Ga+ ion beam at 5 kV (final thinning) until ~100 nm thick"
          },
          {
            "@id": "ada:parameter/semFibsemTAPP/foilThicknessDefault",
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:valueName": "foilThicknessDefault",
            "schema:name": "Foil Thickness",
            "ada:dataType": "number",
            "ada:fieldScope": "session",
            "schema:defaultValue": 100,
            "schema:description": "~100 nm"
          },
          {
            "@id": "ada:parameter/semFibsemTAPP/liftOutMethod",
            "@type": [
              "schema:PropertyValue"
            ],
            "schema:propertyID": [
              {
                "@id": "ada:parameter/semFibsemTAPP/liftOutMethod"
              }
            ],
            "schema:name": "Lift-out Method",
            "schema:value": "In-situ lift-out; ion beam-deposited Pt weld to Cu half grids"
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
        "schema:position": 3,
        "schema:description": "no value available: schema:description"
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "FIB-SEM analytical workflow"
  },
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "NASA Johnson Space Center (JSC), Houston, TX, USA"
  },
  "schema:relatedLink": [
    {
      "schema:linkRelationship": "coupledTechnique",
      "schema:target": {
        "schema:name": "TEM analysis (NASA JSC); BSE/SE Imaging (JEOL 7600F, JSC)"
      },
      "@type": [
        "schema:CreativeWork"
      ],
      "schema:url": "http://www.opengis.net/def/nil/OGC/0/missing"
    }
  ],
  "ada:samplingUnitType": "Grain (Bennu particle) > Sub-volume (FIB section) — \"FIB sections were prepared from particles dispersed on conductive carbon dots on Al SEM pin mounts\" (p.10)",
  "ada:analyticalMode": [
    "TEM Sample Preparation"
  ],
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "semFibsem",
      "schema:termCode": "semFibsem"
    }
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
    "https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/SEM-FIBSEM/tapp/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ada": "https://ada.astromat.org/metadata/",
      "ex": "https://example.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "bios": "https://bioschemas.org/",
      "prov": "http://www.w3.org/ns/prov#"
    }
  ],
  "@id": "ex:semFibsemTAPP-Zega2025-3",
  "@type": [
    "prov:Plan",
    "schema:Action",
    "ada:TAPPDefinition",
    "bios:LabProtocol",
    "schema:HowTo"
  ],
  "schema:name": "semFibsem protocol \u2014 Zega2025-3",
  "schema:description": "Multi-step milling: e-beam C deposition then FIB C capping, 30 kV \u2192 16 kV \u2192 5 kV; Pt weld to Cu half grids",
  "ada:targetMaterialTemplate": {
    "ada:defaultTargetMaterials": [
      "Bennu particles"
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
  "ada:samplingUnitSelectionCriteriaDefault": "N \u2014 the passage states only that \"FIB sections were prepared from particles dispersed on conductive carbon dots on Al SEM pin mounts\" (p.10), and no rule for choosing where to cut",
  "schema:instrument": [
    {
      "schema:additionalType": [
        "SEM",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "schema:manufacturer": {
        "schema:name": "Unknown",
        "@type": [
          "schema:Organization"
        ]
      },
      "schema:model": {
        "schema:name": "Quanta 3D 600",
        "@type": [
          "schema:ProductModel"
        ]
      },
      "schema:hasPart": [
        {
          "schema:additionalType": [
            "Electron Source",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:description": "Field emission gun (FEG) \u2014 subtype not specified",
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Zega2025-3/instrument/SEM/part/Electron-Source"
        },
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "BSE Detector",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Zega2025-3/instrument/SEM/part/BSE-Detector"
        },
        {
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "schema:additionalType": [
            "SE Detector",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "missing",
          "@id": "ex:semFibsemTAPP-Zega2025-3/instrument/SEM/part/SE-Detector"
        }
      ],
      "schema:description": "N/A",
      "ada:acceleratingVoltageDefault": "30 kV (initial milling); 16 kV (intermediate); 5 kV (final thinning)",
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "ada:mappingBeamCurrentDefault": -9999,
      "ada:workingDistanceDefault": -9999,
      "@id": "ex:semFibsemTAPP-Zega2025-3/instrument/SEM"
    },
    {
      "schema:additionalType": [
        "FIBSEM",
        {
          "@id": "https://www.wikidata.org/entity/Q3099911"
        }
      ],
      "schema:hasPart": [
        {
          "schema:additionalType": [
            "Ion Beam Source",
            {
              "@id": "https://www.wikidata.org/entity/Q3099911"
            }
          ],
          "schema:name": "N/A",
          "@type": [
            "schema:Product",
            "schema:Thing"
          ],
          "@id": "ex:semFibsemTAPP-Zega2025-3/instrument/FIBSEM/part/Ion-Beam-Source"
        }
      ],
      "@type": [
        "schema:Product",
        "schema:Thing"
      ],
      "schema:name": "no value available: schema:name",
      "@id": "ex:semFibsemTAPP-Zega2025-3/instrument/FIBSEM"
    }
  ],
  "ada:reportedPropertyTemplate": {
    "ada:reportedPropertyDeclaration": "electron-transparent section (nominal) \u2014 Electron-transparent sections for TEM analysis \u2014 the reported product is the section and its provenance (nominal); no measured variable is reported by this procedure (p.10)",
    "ada:defaultReportedProperties": [
      "electron-transparent section (nominal)"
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
  "schema:actionProcess": {
    "schema:step": [
      {
        "schema:name": "Sample preparation",
        "schema:additionalProperty": [
          {
            "@id": "ada:parameter/semFibsemTAPP/protectiveCoatingDepositionDefault",
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:valueName": "protectiveCoatingDepositionDefault",
            "schema:name": "Protective Coating Deposition",
            "ada:dataType": "string",
            "ada:fieldScope": "session",
            "schema:defaultValue": "Electron-beam deposited carbon (~0.5\u20131 \u00b5m); followed by ion beam-deposited carbon (~2\u20133 \u00b5m capping layer)"
          }
        ],
        "ada:coarseMillingConditionsDefault": "Ga+ ion beam at 30 kV (initial milling); 16 kV (intermediate)",
        "schema:description": "Particles dispersed on conductive carbon dots on Al SEM pin mounts",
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
        "schema:position": 2,
        "schema:additionalProperty": []
      },
      {
        "schema:name": "Ion milling",
        "schema:additionalProperty": [
          {
            "@id": "ada:parameter/semFibsemTAPP/finePolishingConditionsDefault",
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:valueName": "finePolishingConditionsDefault",
            "schema:name": "Fine Polishing Conditions",
            "ada:dataType": "string",
            "ada:fieldScope": "session",
            "schema:defaultValue": "Ga+ ion beam at 5 kV (final thinning) until ~100 nm thick"
          },
          {
            "@id": "ada:parameter/semFibsemTAPP/foilThicknessDefault",
            "@type": [
              "schema:PropertyValueSpecification"
            ],
            "schema:valueName": "foilThicknessDefault",
            "schema:name": "Foil Thickness",
            "ada:dataType": "number",
            "ada:fieldScope": "session",
            "schema:defaultValue": 100,
            "schema:description": "~100 nm"
          },
          {
            "@id": "ada:parameter/semFibsemTAPP/liftOutMethod",
            "@type": [
              "schema:PropertyValue"
            ],
            "schema:propertyID": [
              {
                "@id": "ada:parameter/semFibsemTAPP/liftOutMethod"
              }
            ],
            "schema:name": "Lift-out Method",
            "schema:value": "In-situ lift-out; ion beam-deposited Pt weld to Cu half grids"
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
        "schema:position": 3,
        "schema:description": "no value available: schema:description"
      }
    ],
    "@type": [
      "schema:HowTo"
    ],
    "schema:name": "FIB-SEM analytical workflow"
  },
  "schema:location": {
    "@type": [
      "schema:Place"
    ],
    "schema:name": "NASA Johnson Space Center (JSC), Houston, TX, USA"
  },
  "schema:relatedLink": [
    {
      "schema:linkRelationship": "coupledTechnique",
      "schema:target": {
        "schema:name": "TEM analysis (NASA JSC); BSE/SE Imaging (JEOL 7600F, JSC)"
      },
      "@type": [
        "schema:CreativeWork"
      ],
      "schema:url": "http://www.opengis.net/def/nil/OGC/0/missing"
    }
  ],
  "ada:samplingUnitType": "Grain (Bennu particle) > Sub-volume (FIB section) \u2014 \"FIB sections were prepared from particles dispersed on conductive carbon dots on Al SEM pin mounts\" (p.10)",
  "ada:analyticalMode": [
    "TEM Sample Preparation"
  ],
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "semFibsem",
      "schema:termCode": "semFibsem"
    }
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

ex:semFibsemTAPP-Zega2025-3 a schema1:Action,
        schema1:HowTo,
        prov:Plan,
        ada:TAPPDefinition,
        bios:LabProtocol ;
    schema1:actionProcess [ a schema1:HowTo ;
            schema1:name "FIB-SEM analytical workflow" ;
            schema1:step [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/semFibsemTAPP/finePolishingConditionsDefault>,
                        <https://ada.astromat.org/metadata/parameter/semFibsemTAPP/foilThicknessDefault>,
                        <https://ada.astromat.org/metadata/parameter/semFibsemTAPP/liftOutMethod> ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "no value available: schema:description" ;
                    schema1:name "Ion milling" ;
                    schema1:position 3 ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalProperty <https://ada.astromat.org/metadata/parameter/semFibsemTAPP/protectiveCoatingDepositionDefault> ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:description "Particles dispersed on conductive carbon dots on Al SEM pin mounts" ;
                    schema1:name "Sample preparation" ;
                    schema1:position 1 ;
                    ada:coarseMillingConditionsDefault "Ga+ ion beam at 30 kV (initial milling); 16 kV (intermediate)" ],
                [ a schema1:Action,
                        schema1:HowToStep ;
                    schema1:additionalType bios:LabProcess ;
                    schema1:name "Data processing" ;
                    schema1:position 2 ] ] ;
    schema1:datePublished "no value available: schema:datePublished" ;
    schema1:description "Multi-step milling: e-beam C deposition then FIB C capping, 30 kV → 16 kV → 5 kV; Pt weld to Cu half grids" ;
    schema1:instrument <https://example.org/semFibsemTAPP-Zega2025-3/instrument/FIBSEM>,
        <https://example.org/semFibsemTAPP-Zega2025-3/instrument/SEM> ;
    schema1:location [ a schema1:Place ;
            schema1:name "NASA Johnson Space Center (JSC), Houston, TX, USA" ] ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:name "semFibsem" ;
            schema1:termCode "semFibsem" ] ;
    schema1:name "semFibsem protocol — Zega2025-3" ;
    schema1:relatedLink [ a schema1:CreativeWork ;
            schema1:linkRelationship "coupledTechnique" ;
            schema1:target [ schema1:name "TEM analysis (NASA JSC); BSE/SE Imaging (JEOL 7600F, JSC)" ] ;
            schema1:url "http://www.opengis.net/def/nil/OGC/0/missing" ] ;
    ada:analyticalMode "TEM Sample Preparation" ;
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
    ada:reportedPropertyTemplate [ ada:defaultReportedProperties "electron-transparent section (nominal)" ;
            ada:reportedPropertyColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "reportedProperty" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ;
            ada:reportedPropertyDeclaration "electron-transparent section (nominal) — Electron-transparent sections for TEM analysis — the reported product is the section and its provenance (nominal); no measured variable is reported by this procedure (p.10)" ] ;
    ada:samplingUnitSelectionCriteriaDefault "N — the passage states only that \"FIB sections were prepared from particles dispersed on conductive carbon dots on Al SEM pin mounts\" (p.10), and no rule for choosing where to cut" ;
    ada:samplingUnitType "Grain (Bennu particle) > Sub-volume (FIB section) — \"FIB sections were prepared from particles dispersed on conductive carbon dots on Al SEM pin mounts\" (p.10)" ;
    ada:targetMaterialTemplate [ ada:defaultTargetMaterials "Bennu particles" ;
            ada:targetMaterialColumns [ a schema1:PropertyValueSpecification ;
                    schema1:name "no value available: schema:name" ;
                    schema1:readonlyValue true ;
                    schema1:valueName "targetMaterial" ;
                    schema1:valueRequired true ;
                    ada:cdifPropertyPath "#/schema:variableMeasured/schema:name" ;
                    ada:dataType "string" ;
                    ada:tier "M" ] ] .

<https://ada.astromat.org/metadata/parameter/semFibsemTAPP/finePolishingConditionsDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Ga+ ion beam at 5 kV (final thinning) until ~100 nm thick" ;
    schema1:name "Fine Polishing Conditions" ;
    schema1:valueName "finePolishingConditionsDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/semFibsemTAPP/foilThicknessDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue 100 ;
    schema1:description "~100 nm" ;
    schema1:name "Foil Thickness" ;
    schema1:valueName "foilThicknessDefault" ;
    ada:dataType "number" ;
    ada:fieldScope "session" .

<https://ada.astromat.org/metadata/parameter/semFibsemTAPP/protectiveCoatingDepositionDefault> a schema1:PropertyValueSpecification ;
    schema1:defaultValue "Electron-beam deposited carbon (~0.5–1 µm); followed by ion beam-deposited carbon (~2–3 µm capping layer)" ;
    schema1:name "Protective Coating Deposition" ;
    schema1:valueName "protectiveCoatingDepositionDefault" ;
    ada:dataType "string" ;
    ada:fieldScope "session" .

<https://example.org/semFibsemTAPP-Zega2025-3/instrument/FIBSEM> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "FIBSEM" ;
    schema1:hasPart <https://example.org/semFibsemTAPP-Zega2025-3/instrument/FIBSEM/part/Ion-Beam-Source> ;
    schema1:name "no value available: schema:name" .

<https://example.org/semFibsemTAPP-Zega2025-3/instrument/FIBSEM/part/Ion-Beam-Source> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "Ion Beam Source" ;
    schema1:name "N/A" .

<https://example.org/semFibsemTAPP-Zega2025-3/instrument/SEM> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "SEM" ;
    schema1:description "N/A" ;
    schema1:hasPart <https://example.org/semFibsemTAPP-Zega2025-3/instrument/SEM/part/BSE-Detector>,
        <https://example.org/semFibsemTAPP-Zega2025-3/instrument/SEM/part/Electron-Source>,
        <https://example.org/semFibsemTAPP-Zega2025-3/instrument/SEM/part/SE-Detector> ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "Unknown" ] ;
    schema1:model [ a schema1:ProductModel ;
            schema1:name "Quanta 3D 600" ] ;
    schema1:name "no value available: schema:name" ;
    ada:acceleratingVoltageDefault "30 kV (initial milling); 16 kV (intermediate); 5 kV (final thinning)" ;
    ada:mappingBeamCurrentDefault -9999 ;
    ada:workingDistanceDefault -9999 .

<https://example.org/semFibsemTAPP-Zega2025-3/instrument/SEM/part/BSE-Detector> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "BSE Detector" ;
    schema1:name "missing" .

<https://example.org/semFibsemTAPP-Zega2025-3/instrument/SEM/part/Electron-Source> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "Electron Source" ;
    schema1:description "Field emission gun (FEG) — subtype not specified" ;
    schema1:name "missing" .

<https://example.org/semFibsemTAPP-Zega2025-3/instrument/SEM/part/SE-Detector> a schema1:Product,
        schema1:Thing ;
    schema1:additionalType <https://www.wikidata.org/entity/Q3099911>,
        "SE Detector" ;
    schema1:name "missing" .

<https://ada.astromat.org/metadata/parameter/semFibsemTAPP/liftOutMethod> a schema1:PropertyValue ;
    schema1:name "Lift-out Method" ;
    schema1:propertyID <https://ada.astromat.org/metadata/parameter/semFibsemTAPP/liftOutMethod> ;
    schema1:value "In-situ lift-out; ion beam-deposited Pt weld to Cu half grids" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: FIB-SEM Technique-Aligned Protocol Profile (semFibsemTAPP)
description: 'Focused-ion-beam SEM (FIB-SEM tomography, TEM lamella prep) extension
  of the base TAPP definition. Basic protocol-tier fields are required top-level ada:
  properties; Advanced protocol-tier fields are schema:additionalProperty[] entries.
  No ada:targetSpeciesTemplate. Generated from tapp/Current TAPPs/SEM_FIBSEM_TAPP_v47.csv
  by tools/build_tapp.py.'
allOf:
- $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/tappDefinition/schema.yaml
- $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/modules/core/schema.yaml#/$defs/ProcedureIdentification
- $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/modules/samplingUnitSelection/schema.yaml#/$defs/ProcedureIdentification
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
    schema:instrument:
      type: array
      items:
        type: object
        allOf:
        - if:
            properties:
              schema:additionalType:
                contains:
                  const: SEM
                schema:inDefinedTermSet: ada:vocab/instrumentType
            required:
            - schema:additionalType
          then:
            properties:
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
                    - JEOL
                    - Zeiss
                    - FEI / Thermo Fisher Scientific
                    - Hitachi
                    - Tescan
                    - Phenom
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
              schema:hasPart:
                type: array
                items:
                  type: object
                  allOf:
                  - if:
                      properties:
                        schema:additionalType:
                          contains:
                            const: Electron Source
                          schema:inDefinedTermSet: ada:vocab/instrumentComponentType
                      required:
                      - schema:additionalType
                    then:
                      properties:
                        schema:description:
                          description: Type of electron gun used in the instrument.
                          anyOf:
                          - type: string
                            enum:
                            - Cold-FEG
                            - Schottky FEG (X-FEG)
                            - Schottky FEG (standard)
                            - "Field emission gun (FEG) \u2014 subtype not specified"
                            - LaB6 / CeB6
                            - Tungsten (W)
                            - Unknown
                            - N/A
                            - None
                            - missing
                            readOnly: true
                          - type: array
                            items:
                              type: string
                              enum:
                              - Cold-FEG
                              - Schottky FEG (X-FEG)
                              - Schottky FEG (standard)
                              - "Field emission gun (FEG) \u2014 subtype not specified"
                              - LaB6 / CeB6
                              - Tungsten (W)
                              - Unknown
                              - N/A
                              - None
                              - missing
                              readOnly: true
                      required:
                      - schema:description
                  - if:
                      properties:
                        schema:additionalType:
                          contains:
                            const: SE Detector
                          schema:inDefinedTermSet: ada:vocab/instrumentComponentType
                      required:
                      - schema:additionalType
                    then:
                      properties:
                        schema:name:
                          description: Type of secondary electron detector used. Everhart-Thornley
                            (ET) detector is the standard off-axis collector sensitive
                            to SE2 and some BSE; in-lens (TLD) detectors collect high-resolution
                            SE1 signal at short working distances; GSED/ESED detectors
                            operate in VP/ESEM mode by using the chamber gas as the
                            signal amplification medium.
                          anyOf:
                          - type: string
                            enum:
                            - Everhart-Thornley (ET)
                            - In-lens / TLD (through-the-lens)
                            - GSED (VP/ESEM)
                            - ESED (VP/ESEM)
                            - N/A
                            - None
                            - missing
                            schema:inDefinedTermSet: ada:vocab/se-detector-type
                            readOnly: true
                          - type: array
                            items:
                              type: string
                              enum:
                              - Everhart-Thornley (ET)
                              - In-lens / TLD (through-the-lens)
                              - GSED (VP/ESEM)
                              - ESED (VP/ESEM)
                              - N/A
                              - None
                              - missing
                              schema:inDefinedTermSet: ada:vocab/se-detector-type
                              readOnly: true
                      required:
                      - schema:name
                  - if:
                      properties:
                        schema:additionalType:
                          contains:
                            const: BSE Detector
                          schema:inDefinedTermSet: ada:vocab/instrumentComponentType
                      required:
                      - schema:additionalType
                    then:
                      properties:
                        schema:name:
                          description: Type of backscattered electron detector. Segmented
                            detectors can operate in composition mode (segments summed)
                            or topography mode (differential signal between segments).
                          anyOf:
                          - type: string
                            enum:
                            - Solid-state diode (single)
                            - Solid-state diode (segmented, composition mode)
                            - Solid-state diode (segmented, topography mode)
                            - Solid-state diode (segmented, mode not specified)
                            - Solid-state diode (type not specified)
                            - In-lens BSE
                            - YAG scintillator
                            - N/A
                            - None
                            - missing
                            schema:inDefinedTermSet: ada:vocab/bse-detector-type
                            readOnly: true
                          - type: array
                            items:
                              type: string
                              enum:
                              - Solid-state diode (single)
                              - Solid-state diode (segmented, composition mode)
                              - Solid-state diode (segmented, topography mode)
                              - Solid-state diode (segmented, mode not specified)
                              - Solid-state diode (type not specified)
                              - In-lens BSE
                              - YAG scintillator
                              - N/A
                              - None
                              - missing
                              schema:inDefinedTermSet: ada:vocab/bse-detector-type
                              readOnly: true
                      required:
                      - schema:name
                allOf:
                - contains:
                    properties:
                      schema:additionalType:
                        contains:
                          const: Electron Source
                        schema:inDefinedTermSet: ada:vocab/instrumentComponentType
                    required:
                    - schema:additionalType
                - contains:
                    properties:
                      schema:additionalType:
                        contains:
                          const: SE Detector
                        schema:inDefinedTermSet: ada:vocab/instrumentComponentType
                    required:
                    - schema:additionalType
                - contains:
                    properties:
                      schema:additionalType:
                        contains:
                          const: BSE Detector
                        schema:inDefinedTermSet: ada:vocab/instrumentComponentType
                    required:
                    - schema:additionalType
              schema:description:
                description: "Broad platform type of the instrument. 'Standard SEM':
                  dedicated electron-only SEM column. 'FIB-SEM dual-beam': combined
                  focused ion beam and SEM columns (enables TEM specimen preparation,
                  3D serial sectioning, ion-beam milling). 'VP-SEM': variable-pressure
                  SEM, a dry gas at low chamber pressure for uncoated or charging
                  specimens. 'ESEM': environmental SEM, water vapour at higher pressure
                  for hydrated specimens, requiring a gaseous secondary electron detector.
                  Where an instrument combines categories, join them with '; ' \u2014
                  'FIB-SEM dual-beam; VP-SEM' \u2014 rather than looking for a combined
                  member. This field records the COLUMN AND CHAMBER configuration
                  only: field emission is a source type and belongs in Electron Source,
                  not here."
                anyOf:
                - type: string
                  enum:
                  - Standard SEM
                  - FIB-SEM dual-beam
                  - VP-SEM
                  - ESEM
                  - N/A
                  - None
                  - missing
                  readOnly: true
                - type: array
                  items:
                    type: string
                    enum:
                    - Standard SEM
                    - FIB-SEM dual-beam
                    - VP-SEM
                    - ESEM
                    - N/A
                    - None
                    - missing
                    readOnly: true
              ada:acceleratingVoltageDefault:
                description: Electron beam accelerating voltage in kilovolts.
                anyOf:
                - type: number
                - type: string
              ada:workingDistanceDefault:
                description: Distance between the objective lens pole piece and the
                  specimen surface in millimetres.
                anyOf:
                - type: number
                - type: string
              ada:mappingBeamCurrentDefault:
                description: 'Electron beam probe current used while the beam scans
                  an area: an X-ray or CL map, an EBSD map, or an SE or BSE image,
                  including images taken during FIB-SEM work. For sub-nA values use
                  decimal notation (e.g., 0.4 nA). Ion-beam currents used for milling
                  belong in the milling condition fields.'
                anyOf:
                - type: number
                - type: string
            required:
            - ada:acceleratingVoltageDefault
            - ada:mappingBeamCurrentDefault
            - ada:workingDistanceDefault
            - schema:description
            - schema:manufacturer
            - schema:model
        - if:
            properties:
              schema:additionalType:
                contains:
                  const: FIBSEM
                schema:inDefinedTermSet: ada:vocab/instrumentType
            required:
            - schema:additionalType
          then:
            properties:
              schema:hasPart:
                type: array
                items:
                  type: object
                  allOf:
                  - if:
                      properties:
                        schema:additionalType:
                          contains:
                            const: Ion Beam Source
                          schema:inDefinedTermSet: ada:vocab/instrumentComponentType
                      required:
                      - schema:additionalType
                    then:
                      properties:
                        schema:name:
                          description: Ion beam source type in a FIB-SEM dual-beam
                            system.
                          anyOf:
                          - type: string
                            enum:
                            - Gallium LMIS (Ga+)
                            - Xenon plasma FIB (PFIB)
                            - Helium GFIS
                            - Neon GFIS
                            - N/A
                            - None
                            - missing
                            schema:inDefinedTermSet: ada:vocab/ion-beam-source
                            readOnly: true
                          - type: array
                            items:
                              type: string
                              enum:
                              - Gallium LMIS (Ga+)
                              - Xenon plasma FIB (PFIB)
                              - Helium GFIS
                              - Neon GFIS
                              - N/A
                              - None
                              - missing
                              schema:inDefinedTermSet: ada:vocab/ion-beam-source
                              readOnly: true
                      required:
                      - schema:name
                allOf:
                - contains:
                    properties:
                      schema:additionalType:
                        contains:
                          const: Ion Beam Source
                        schema:inDefinedTermSet: ada:vocab/instrumentComponentType
                    required:
                    - schema:additionalType
      allOf:
      - contains:
          properties:
            schema:additionalType:
              contains:
                const: SEM
              schema:inDefinedTermSet: ada:vocab/instrumentType
          required:
          - schema:additionalType
      - contains:
          properties:
            schema:additionalType:
              contains:
                const: FIBSEM
              schema:inDefinedTermSet: ada:vocab/instrumentType
          required:
          - schema:additionalType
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
        anyOf:
        - title: Dwell Time per Pixel
          description: Time the electron beam dwells on each pixel during raster scanning,
            or on each step position during mapping, in microseconds or milliseconds.
          type: object
          properties:
            '@id':
              const: ada:parameter/semFibsemTAPP/dwellTimePerPixelDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: dwellTimePerPixelDefault
            schema:name:
              const: Dwell Time per Pixel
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
        - title: 3D Image Registration
          description: Method used to align consecutive SEM image slices in the 3D
            stack to correct for drift, vibration, and curtaining artifacts. Include
            software used.
          type: object
          properties:
            '@id':
              const: ada:parameter/semFibsemTAPP/imageRegistration3DDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: imageRegistration3DDefault
            schema:name:
              const: 3D Image Registration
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
        - title: Segmentation Method
          description: Method and software used to separate distinct phases or features
            in the reconstructed 3D volume, turning the grayscale volume into labelled
            regions.
          type: object
          properties:
            '@id':
              const: ada:parameter/semFibsemTAPP/segmentationMethodDefault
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
      allOf:
      - contains:
          title: Dwell Time per Pixel
          description: Time the electron beam dwells on each pixel during raster scanning,
            or on each step position during mapping, in microseconds or milliseconds.
          type: object
          properties:
            '@id':
              const: ada:parameter/semFibsemTAPP/dwellTimePerPixelDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: dwellTimePerPixelDefault
            schema:name:
              const: Dwell Time per Pixel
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
      - contains:
          title: 3D Image Registration
          description: Method used to align consecutive SEM image slices in the 3D
            stack to correct for drift, vibration, and curtaining artifacts. Include
            software used.
          type: object
          properties:
            '@id':
              const: ada:parameter/semFibsemTAPP/imageRegistration3DDefault
            '@type':
              const:
              - schema:PropertyValueSpecification
            schema:valueName:
              const: imageRegistration3DDefault
            schema:name:
              const: 3D Image Registration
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
          title: Segmentation Method
          description: Method and software used to separate distinct phases or features
            in the reconstructed 3D volume, turning the grayscale volume into labelled
            regions.
          type: object
          properties:
            '@id':
              const: ada:parameter/semFibsemTAPP/segmentationMethodDefault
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
                    const: Sample preparation
                required:
                - schema:name
              then:
                properties:
                  schema:additionalProperty:
                    type: array
                    items:
                      title: Protective Coating Deposition
                      description: 'Type and deposition conditions of the protective
                        coating applied to the sample surface before FIB milling.
                        E-beam deposition should be applied as the initial layer.
                        Typical coatings: platinum (Pt) or carbon (C). State material,
                        deposition method, beam conditions, and approximate thickness.'
                      type: object
                      properties:
                        '@id':
                          const: ada:parameter/semFibsemTAPP/protectiveCoatingDepositionDefault
                        '@type':
                          const:
                          - schema:PropertyValueSpecification
                        schema:valueName:
                          const: protectiveCoatingDepositionDefault
                        schema:name:
                          const: Protective Coating Deposition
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
                        title: Protective Coating Deposition
                        description: 'Type and deposition conditions of the protective
                          coating applied to the sample surface before FIB milling.
                          E-beam deposition should be applied as the initial layer.
                          Typical coatings: platinum (Pt) or carbon (C). State material,
                          deposition method, beam conditions, and approximate thickness.'
                        type: object
                        properties:
                          '@id':
                            const: ada:parameter/semFibsemTAPP/protectiveCoatingDepositionDefault
                          '@type':
                            const:
                            - schema:PropertyValueSpecification
                          schema:valueName:
                            const: protectiveCoatingDepositionDefault
                          schema:name:
                            const: Protective Coating Deposition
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
                  ada:coarseMillingConditionsDefault:
                    description: 'Ion beam voltage and current used for bulk material
                      removal during FIB milling. For TEM specimen preparation: bulk
                      trenching to isolate the lamella and intermediate thinning.
                      For 3D tomography: face preparation and initial slice removal.'
                    anyOf:
                    - type: string
                    - type: array
                      items:
                        type: string
                required:
                - ada:coarseMillingConditionsDefault
            - if:
                properties:
                  schema:name:
                    const: Ion milling
                required:
                - schema:name
              then:
                properties:
                  schema:additionalProperty:
                    type: array
                    items:
                      anyOf:
                      - title: Fine Polishing Conditions
                        description: Ion beam voltage and current for final thinning
                          and surface polishing of the TEM lamella.
                        type: object
                        properties:
                          '@id':
                            const: ada:parameter/semFibsemTAPP/finePolishingConditionsDefault
                          '@type':
                            const:
                            - schema:PropertyValueSpecification
                          schema:valueName:
                            const: finePolishingConditionsDefault
                          schema:name:
                            const: Fine Polishing Conditions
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
                      - title: Foil Thickness
                        description: Target thickness of the electron-transparent
                          TEM lamella after final FIB polishing, in nanometres. Actual
                          thickness may differ from target.
                        type: object
                        properties:
                          '@id':
                            const: ada:parameter/semFibsemTAPP/foilThicknessDefault
                          '@type':
                            const:
                            - schema:PropertyValueSpecification
                          schema:valueName:
                            const: foilThicknessDefault
                          schema:name:
                            const: Foil Thickness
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
                      - title: Lift-out Method
                        description: Method used to transfer the FIB-prepared lamella
                          to the TEM support grid. In-situ lift-out uses a micromanipulator
                          inside the FIB-SEM chamber.
                        type: object
                        properties:
                          '@id':
                            const: ada:parameter/semFibsemTAPP/liftOutMethod
                          '@type':
                            const:
                            - schema:PropertyValue
                          schema:propertyID:
                            const:
                            - '@id': ada:parameter/semFibsemTAPP/liftOutMethod
                          schema:name:
                            const: Lift-out Method
                          schema:value:
                            type: string
                          schema:inDefinedTermSet:
                            const:
                              '@id': ada:vocab/lift-out-method
                        required:
                        - '@id'
                        - '@type'
                        - schema:propertyID
                        - schema:name
                        - schema:value
                        readOnly: true
                      - title: Slice Thickness
                        description: Thickness of each FIB-milled slice during serial
                          sectioning in nanometres.
                        type: object
                        properties:
                          '@id':
                            const: ada:parameter/semFibsemTAPP/sliceThicknessDefault
                          '@type':
                            const:
                            - schema:PropertyValueSpecification
                          schema:valueName:
                            const: sliceThicknessDefault
                          schema:name:
                            const: Slice Thickness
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
                            const: nm
                        required:
                        - '@id'
                        - '@type'
                        - schema:valueName
                        - schema:name
                        - ada:dataType
                        - ada:fieldScope
                    allOf:
                    - contains:
                        title: Fine Polishing Conditions
                        description: Ion beam voltage and current for final thinning
                          and surface polishing of the TEM lamella.
                        type: object
                        properties:
                          '@id':
                            const: ada:parameter/semFibsemTAPP/finePolishingConditionsDefault
                          '@type':
                            const:
                            - schema:PropertyValueSpecification
                          schema:valueName:
                            const: finePolishingConditionsDefault
                          schema:name:
                            const: Fine Polishing Conditions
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
                        title: Foil Thickness
                        description: Target thickness of the electron-transparent
                          TEM lamella after final FIB polishing, in nanometres. Actual
                          thickness may differ from target.
                        type: object
                        properties:
                          '@id':
                            const: ada:parameter/semFibsemTAPP/foilThicknessDefault
                          '@type':
                            const:
                            - schema:PropertyValueSpecification
                          schema:valueName:
                            const: foilThicknessDefault
                          schema:name:
                            const: Foil Thickness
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
                    - contains:
                        title: Lift-out Method
                        description: Method used to transfer the FIB-prepared lamella
                          to the TEM support grid. In-situ lift-out uses a micromanipulator
                          inside the FIB-SEM chamber.
                        type: object
                        properties:
                          '@id':
                            const: ada:parameter/semFibsemTAPP/liftOutMethod
                          '@type':
                            const:
                            - schema:PropertyValue
                          schema:propertyID:
                            const:
                            - '@id': ada:parameter/semFibsemTAPP/liftOutMethod
                          schema:name:
                            const: Lift-out Method
                          schema:value:
                            type: string
                          schema:inDefinedTermSet:
                            const:
                              '@id': ada:vocab/lift-out-method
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
                        title: Slice Thickness
                        description: Thickness of each FIB-milled slice during serial
                          sectioning in nanometres.
                        type: object
                        properties:
                          '@id':
                            const: ada:parameter/semFibsemTAPP/sliceThicknessDefault
                          '@type':
                            const:
                            - schema:PropertyValueSpecification
                          schema:valueName:
                            const: sliceThicknessDefault
                          schema:name:
                            const: Slice Thickness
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
                            const: nm
                        required:
                        - '@id'
                        - '@type'
                        - schema:valueName
                        - schema:name
                        - ada:dataType
                        - ada:fieldScope
                      minContains: 0
                      maxContains: 1
                  schema:description:
                    description: Ion beam voltage and current used to mill each slice
                      during FIB-SEM serial sectioning.
                    anyOf:
                    - type: string
                    - type: array
                      items:
                        type: string
                required:
                - schema:description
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
                      $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/modules/core/schema.yaml#/$defs/Param_Procedure_constantsReferenceValues
                    allOf:
                    - contains:
                        $ref: https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/BaseSchema/modules/core/schema.yaml#/$defs/Param_Procedure_constantsReferenceValues
                      minContains: 0
                      maxContains: 1
          allOf:
          - contains:
              properties:
                schema:name:
                  const: Sample preparation
              required:
              - schema:name
          - contains:
              properties:
                schema:name:
                  const: Ion milling
              required:
              - schema:name
          - contains:
              properties:
                schema:name:
                  const: Data processing
              required:
              - schema:name
    ada:analyticalMode:
      type: array
      items:
        type: string
        enum:
        - TEM Sample Preparation
        - 3D Tomography
x-bblocks-metadata:
  itemIdentifier: ogch.techniqueProfile.geochemProfile.SEM-FIBSEM.tapp
  register: https://amds-ldeo.github.io/geochemBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-18'

```

Links to the schema:

* YAML version: [schema.yaml](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/SEM-FIBSEM/tapp/schema.json)
* JSON version: [schema.json](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/SEM-FIBSEM/tapp/schema.yaml)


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
[context.jsonld](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/techniqueProfile/geochemProfile/SEM-FIBSEM/tapp/context.jsonld)

## Sources

* [SEM_FIBSEM_TAPP_v4.xlsx (TAPP worksheet)](https://github.com/amds-ldeo/geochemBuildingBlocks/tree/main/docs)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/amds-ldeo/geochemBuildingBlocks](https://github.com/amds-ldeo/geochemBuildingBlocks)
* Path: `_sources/techniqueProfile/geochemProfile/SEM-FIBSEM/tapp`

