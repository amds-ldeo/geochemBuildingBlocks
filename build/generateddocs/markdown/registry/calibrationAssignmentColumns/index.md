
# Calibration-Assignment-Column Specification Registry (Schema)

`ogch.registry.calibrationAssignmentColumns` *v0.1*

Registry of reusable schema:PropertyValueSpecification calibration-assignment column definitions derived from technique TAPP workbooks. Each $def constrains one column of the calibration assignment table -- which standard calibrates which target species, in which target material, in what role. A row is keyed by (target material x target species), a cross-product, so the table carries two key columns and neither is unique per row. The role is the COLUMN's identity, not a value in a role column. TAPP building blocks reference these definitions via fragment $refs so they resolve locally through the building-block register. The root only hosts $defs; it has no instantiable properties of its own.

[*Status*](http://www.opengis.net/def/status): Under development

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: ADA Calibration-Assignment-Column Specification Registry
description: Registry of reusable schema:PropertyValueSpecification calibration-assignment-column
  definitions derived from technique TAPP workbooks. Each $def constrains one column
  of the calibration assignment table - which standard calibrates which target species,
  in which target material, in what role. A row is keyed by (target material x target
  species), a CROSS-PRODUCT, so the table carries two key columns and neither is unique
  per row. The ROLE is the column's identity rather than a value in a role column
  - calibrationStandard is the primary-calibration role and qualityControlStandards
  the secondary one - so a standard serving as primary for one phase and secondary
  for another is two rows differing in which column is filled. TAPP building blocks
  reference these definitions via fragment $refs (schema.yaml#/$defs/<name>) so they
  resolve locally through the building-block register. The root only hosts $defs;
  it has no instantiable properties of its own.
type: object
$defs:
  epma_calibrationStandard:
    title: Calibration Standard
    description: "The reference material against which each target species is calibrated
      in each target material, converting raw signal intensities to concentrations,
      or anchoring an isotope ratio as the bracketing standard. Name an entry in Reference
      Materials. Where calibration instead uses the vendor's stored library or theoretical
      response factors rather than measured reference materials \u2014 'standardless'
      or 'semi-quantitative' quantification \u2014 record that here, naming the library
      or model used. 'None' means no calibration was performed at all, which is a
      different answer."
    type: object
    properties:
      '@id':
        const: ada:calibrationAssignmentColumn/epmaTAPP/calibrationStandard
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: calibrationStandard
      schema:name:
        const: Calibration Standard
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: M
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
    - schema:defaultValue
  epma_qualityControlStandards:
    title: Quality-Control Standards
    description: The reference material(s) run as unknowns to check the results for
      each target species in each target material, assessing accuracy independently
      of the calibration and monitoring drift. Name one or more entries in Reference
      Materials.
    type: object
    properties:
      '@id':
        const: ada:calibrationAssignmentColumn/epmaTAPP/qualityControlStandards
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: qualityControlStandards
      schema:name:
        const: Quality-Control Standards
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: M
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
    - schema:defaultValue
  laMcicpmsUPb_calibrationStandard:
    title: Calibration Standard
    description: "The reference material against which each target species is calibrated
      in each target material, converting raw signal intensities to concentrations,
      or anchoring an isotope ratio as the bracketing standard. Name an entry in Reference
      Materials. Where calibration instead uses the vendor's stored library or theoretical
      response factors rather than measured reference materials \u2014 'standardless'
      or 'semi-quantitative' quantification \u2014 record that here, naming the library
      or model used. 'None' means no calibration was performed at all, which is a
      different answer."
    type: object
    properties:
      '@id':
        const: ada:calibrationAssignmentColumn/laMcicpmsUPbTAPP/calibrationStandard
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: calibrationStandard
      schema:name:
        const: Calibration Standard
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: M
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
    - schema:defaultValue
  laMcicpmsUPb_qualityControlStandards:
    title: Quality-Control Standards
    description: The reference material(s) run as unknowns to check the results for
      each target species in each target material, assessing accuracy independently
      of the calibration and monitoring drift. Name one or more entries in Reference
      Materials.
    type: object
    properties:
      '@id':
        const: ada:calibrationAssignmentColumn/laMcicpmsUPbTAPP/qualityControlStandards
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: qualityControlStandards
      schema:name:
        const: Quality-Control Standards
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: M
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
    - schema:defaultValue
  laMcicpms_calibrationStandard:
    title: Calibration Standard
    description: "The reference material against which each target species is calibrated
      in each target material, converting raw signal intensities to concentrations,
      or anchoring an isotope ratio as the bracketing standard. Name an entry in Reference
      Materials. Where calibration instead uses the vendor's stored library or theoretical
      response factors rather than measured reference materials \u2014 'standardless'
      or 'semi-quantitative' quantification \u2014 record that here, naming the library
      or model used. 'None' means no calibration was performed at all, which is a
      different answer."
    type: object
    properties:
      '@id':
        const: ada:calibrationAssignmentColumn/laMcicpmsTAPP/calibrationStandard
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: calibrationStandard
      schema:name:
        const: Calibration Standard
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: M
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
    - schema:defaultValue
  laMcicpms_qualityControlStandards:
    title: Quality-Control Standards
    description: The reference material(s) run as unknowns to check the results for
      each target species in each target material, assessing accuracy independently
      of the calibration and monitoring drift. Name one or more entries in Reference
      Materials.
    type: object
    properties:
      '@id':
        const: ada:calibrationAssignmentColumn/laMcicpmsTAPP/qualityControlStandards
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: qualityControlStandards
      schema:name:
        const: Quality-Control Standards
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: M
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
    - schema:defaultValue
  laQicpmsUPb_calibrationStandard:
    title: Calibration Standard
    description: "The reference material against which each target species is calibrated
      in each target material, converting raw signal intensities to concentrations,
      or anchoring an isotope ratio as the bracketing standard. Name an entry in Reference
      Materials. Where calibration instead uses the vendor's stored library or theoretical
      response factors rather than measured reference materials \u2014 'standardless'
      or 'semi-quantitative' quantification \u2014 record that here, naming the library
      or model used. 'None' means no calibration was performed at all, which is a
      different answer."
    type: object
    properties:
      '@id':
        const: ada:calibrationAssignmentColumn/laQicpmsUPbTAPP/calibrationStandard
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: calibrationStandard
      schema:name:
        const: Calibration Standard
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: M
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
    - schema:defaultValue
  laQicpmsUPb_qualityControlStandards:
    title: Quality-Control Standards
    description: The reference material(s) run as unknowns to check the results for
      each target species in each target material, assessing accuracy independently
      of the calibration and monitoring drift. Name one or more entries in Reference
      Materials.
    type: object
    properties:
      '@id':
        const: ada:calibrationAssignmentColumn/laQicpmsUPbTAPP/qualityControlStandards
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: qualityControlStandards
      schema:name:
        const: Quality-Control Standards
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: M
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
    - schema:defaultValue
  laQicpms_calibrationStandard:
    title: Calibration Standard
    description: "The reference material against which each target species is calibrated
      in each target material, converting raw signal intensities to concentrations,
      or anchoring an isotope ratio as the bracketing standard. Name an entry in Reference
      Materials. Where calibration instead uses the vendor's stored library or theoretical
      response factors rather than measured reference materials \u2014 'standardless'
      or 'semi-quantitative' quantification \u2014 record that here, naming the library
      or model used. 'None' means no calibration was performed at all, which is a
      different answer."
    type: object
    properties:
      '@id':
        const: ada:calibrationAssignmentColumn/laQicpmsTAPP/calibrationStandard
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: calibrationStandard
      schema:name:
        const: Calibration Standard
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: M
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
    - schema:defaultValue
  laQicpms_qualityControlStandards:
    title: Quality-Control Standards
    description: The reference material(s) run as unknowns to check the results for
      each target species in each target material, assessing accuracy independently
      of the calibration and monitoring drift. Name one or more entries in Reference
      Materials.
    type: object
    properties:
      '@id':
        const: ada:calibrationAssignmentColumn/laQicpmsTAPP/qualityControlStandards
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: qualityControlStandards
      schema:name:
        const: Quality-Control Standards
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: M
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
    - schema:defaultValue
  laSficpmsUPb_calibrationStandard:
    title: Calibration Standard
    description: "The reference material against which each target species is calibrated
      in each target material, converting raw signal intensities to concentrations,
      or anchoring an isotope ratio as the bracketing standard. Name an entry in Reference
      Materials. Where calibration instead uses the vendor's stored library or theoretical
      response factors rather than measured reference materials \u2014 'standardless'
      or 'semi-quantitative' quantification \u2014 record that here, naming the library
      or model used. 'None' means no calibration was performed at all, which is a
      different answer."
    type: object
    properties:
      '@id':
        const: ada:calibrationAssignmentColumn/laSficpmsUPbTAPP/calibrationStandard
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: calibrationStandard
      schema:name:
        const: Calibration Standard
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: M
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
    - schema:defaultValue
  laSficpmsUPb_qualityControlStandards:
    title: Quality-Control Standards
    description: The reference material(s) run as unknowns to check the results for
      each target species in each target material, assessing accuracy independently
      of the calibration and monitoring drift. Name one or more entries in Reference
      Materials.
    type: object
    properties:
      '@id':
        const: ada:calibrationAssignmentColumn/laSficpmsUPbTAPP/qualityControlStandards
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: qualityControlStandards
      schema:name:
        const: Quality-Control Standards
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: M
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
    - schema:defaultValue
  laSficpms_calibrationStandard:
    title: Calibration Standard
    description: "The reference material against which each target species is calibrated
      in each target material, converting raw signal intensities to concentrations,
      or anchoring an isotope ratio as the bracketing standard. Name an entry in Reference
      Materials. Where calibration instead uses the vendor's stored library or theoretical
      response factors rather than measured reference materials \u2014 'standardless'
      or 'semi-quantitative' quantification \u2014 record that here, naming the library
      or model used. 'None' means no calibration was performed at all, which is a
      different answer."
    type: object
    properties:
      '@id':
        const: ada:calibrationAssignmentColumn/laSficpmsTAPP/calibrationStandard
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: calibrationStandard
      schema:name:
        const: Calibration Standard
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: M
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
    - schema:defaultValue
  laSficpms_qualityControlStandards:
    title: Quality-Control Standards
    description: The reference material(s) run as unknowns to check the results for
      each target species in each target material, assessing accuracy independently
      of the calibration and monitoring drift. Name one or more entries in Reference
      Materials.
    type: object
    properties:
      '@id':
        const: ada:calibrationAssignmentColumn/laSficpmsTAPP/qualityControlStandards
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: qualityControlStandards
      schema:name:
        const: Quality-Control Standards
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: M
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
    - schema:defaultValue
  semComposition_calibrationStandard:
    title: Calibration Standard
    description: "The reference material against which each target species is calibrated
      in each target material, converting raw signal intensities to concentrations,
      or anchoring an isotope ratio as the bracketing standard. Name an entry in Reference
      Materials. Where calibration instead uses the vendor's stored library or theoretical
      response factors rather than measured reference materials \u2014 'standardless'
      or 'semi-quantitative' quantification \u2014 record that here, naming the library
      or model used. 'None' means no calibration was performed at all, which is a
      different answer."
    type: object
    properties:
      '@id':
        const: ada:calibrationAssignmentColumn/semCompositionTAPP/calibrationStandard
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: calibrationStandard
      schema:name:
        const: Calibration Standard
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: M
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
    - schema:defaultValue
  semComposition_qualityControlStandards:
    title: Quality-Control Standards
    description: The reference material(s) run as unknowns to check the results for
      each target species in each target material, assessing accuracy independently
      of the calibration and monitoring drift. Name one or more entries in Reference
      Materials.
    type: object
    properties:
      '@id':
        const: ada:calibrationAssignmentColumn/semCompositionTAPP/qualityControlStandards
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: qualityControlStandards
      schema:name:
        const: Quality-Control Standards
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: M
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
    - schema:defaultValue
  sem_calibrationStandard:
    title: Calibration Standard
    description: "The reference material against which each target species is calibrated
      in each target material, converting raw signal intensities to concentrations,
      or anchoring an isotope ratio as the bracketing standard. Name an entry in Reference
      Materials. Where calibration instead uses the vendor's stored library or theoretical
      response factors rather than measured reference materials \u2014 'standardless'
      or 'semi-quantitative' quantification \u2014 record that here, naming the library
      or model used. 'None' means no calibration was performed at all, which is a
      different answer."
    type: object
    properties:
      '@id':
        const: ada:calibrationAssignmentColumn/semTAPP/calibrationStandard
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: calibrationStandard
      schema:name:
        const: Calibration Standard
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: M
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
    - schema:defaultValue
  sem_qualityControlStandards:
    title: Quality-Control Standards
    description: The reference material(s) run as unknowns to check the results for
      each target species in each target material, assessing accuracy independently
      of the calibration and monitoring drift. Name one or more entries in Reference
      Materials.
    type: object
    properties:
      '@id':
        const: ada:calibrationAssignmentColumn/semTAPP/qualityControlStandards
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: qualityControlStandards
      schema:name:
        const: Quality-Control Standards
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: M
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
    - schema:defaultValue
  solutionMcicpms_calibrationStandard:
    title: Calibration Standard
    description: "The reference material against which each target species is calibrated
      in each target material, converting raw signal intensities to concentrations,
      or anchoring an isotope ratio as the bracketing standard. Name an entry in Reference
      Materials. Where calibration instead uses the vendor's stored library or theoretical
      response factors rather than measured reference materials \u2014 'standardless'
      or 'semi-quantitative' quantification \u2014 record that here, naming the library
      or model used. 'None' means no calibration was performed at all, which is a
      different answer."
    type: object
    properties:
      '@id':
        const: ada:calibrationAssignmentColumn/solutionMcicpmsTAPP/calibrationStandard
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: calibrationStandard
      schema:name:
        const: Calibration Standard
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: M
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
    - schema:defaultValue
  solutionMcicpms_qualityControlStandards:
    title: Quality-Control Standards
    description: The reference material(s) run as unknowns to check the results for
      each target species in each target material, assessing accuracy independently
      of the calibration and monitoring drift. Name one or more entries in Reference
      Materials.
    type: object
    properties:
      '@id':
        const: ada:calibrationAssignmentColumn/solutionMcicpmsTAPP/qualityControlStandards
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: qualityControlStandards
      schema:name:
        const: Quality-Control Standards
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: M
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
    - schema:defaultValue
  solutionQicpms_calibrationStandard:
    title: Calibration Standard
    description: "The reference material against which each target species is calibrated
      in each target material, converting raw signal intensities to concentrations,
      or anchoring an isotope ratio as the bracketing standard. Name an entry in Reference
      Materials. Where calibration instead uses the vendor's stored library or theoretical
      response factors rather than measured reference materials \u2014 'standardless'
      or 'semi-quantitative' quantification \u2014 record that here, naming the library
      or model used. 'None' means no calibration was performed at all, which is a
      different answer."
    type: object
    properties:
      '@id':
        const: ada:calibrationAssignmentColumn/solutionQicpmsTAPP/calibrationStandard
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: calibrationStandard
      schema:name:
        const: Calibration Standard
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: M
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
    - schema:defaultValue
  solutionQicpms_qualityControlStandards:
    title: Quality-Control Standards
    description: The reference material(s) run as unknowns to check the results for
      each target species in each target material, assessing accuracy independently
      of the calibration and monitoring drift. Name one or more entries in Reference
      Materials.
    type: object
    properties:
      '@id':
        const: ada:calibrationAssignmentColumn/solutionQicpmsTAPP/qualityControlStandards
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: qualityControlStandards
      schema:name:
        const: Quality-Control Standards
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: M
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
    - schema:defaultValue
  solutionSficpms_calibrationStandard:
    title: Calibration Standard
    description: "The reference material against which each target species is calibrated
      in each target material, converting raw signal intensities to concentrations,
      or anchoring an isotope ratio as the bracketing standard. Name an entry in Reference
      Materials. Where calibration instead uses the vendor's stored library or theoretical
      response factors rather than measured reference materials \u2014 'standardless'
      or 'semi-quantitative' quantification \u2014 record that here, naming the library
      or model used. 'None' means no calibration was performed at all, which is a
      different answer."
    type: object
    properties:
      '@id':
        const: ada:calibrationAssignmentColumn/solutionSficpmsTAPP/calibrationStandard
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: calibrationStandard
      schema:name:
        const: Calibration Standard
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: M
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
    - schema:defaultValue
  solutionSficpms_qualityControlStandards:
    title: Quality-Control Standards
    description: The reference material(s) run as unknowns to check the results for
      each target species in each target material, assessing accuracy independently
      of the calibration and monitoring drift. Name one or more entries in Reference
      Materials.
    type: object
    properties:
      '@id':
        const: ada:calibrationAssignmentColumn/solutionSficpmsTAPP/qualityControlStandards
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: qualityControlStandards
      schema:name:
        const: Quality-Control Standards
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: M
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
    - schema:defaultValue
x-bblocks-metadata:
  itemIdentifier: ogch.registry.calibrationAssignmentColumns
  register: https://amds-ldeo.github.io/geochemBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-18'

```

Links to the schema:

* YAML version: [schema.yaml](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/registry/calibrationAssignmentColumns/schema.json)
* JSON version: [schema.json](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/registry/calibrationAssignmentColumns/schema.yaml)

## Sources

* [ADA Metadata Schema v3](https://github.com/amds-ldeo/metadata)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/amds-ldeo/geochemBuildingBlocks](https://github.com/amds-ldeo/geochemBuildingBlocks)
* Path: `_sources/registry/calibrationAssignmentColumns`

