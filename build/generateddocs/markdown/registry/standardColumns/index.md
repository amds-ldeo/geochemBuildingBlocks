
# Standard-Column Specification Registry (Schema)

`ogch.registry.standardColumns` *v0.1*

Registry of reusable schema:PropertyValueSpecification standard column definitions derived from technique TAPP workbooks. Each $def constrains one column of the standards table -- the reference materials a procedure calibrates against. A row of that table is a standard BY the thing it standardizes, so one standard appears once per target and the identifier column is not unique per row. TAPP building blocks reference these definitions via fragment $refs so they resolve locally through the building-block register. The root only hosts $defs; it has no instantiable properties of its own.

[*Status*](http://www.opengis.net/def/status): Under development

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: ADA Standard-Column Specification Registry
description: Registry of reusable schema:PropertyValueSpecification standard-column
  definitions derived from technique TAPP workbooks. Each $def constrains one column
  of the standards table - the reference materials a procedure calibrates against,
  and the certified values it takes from them. A row of that table is keyed by (standard
  x reported property), a CROSS-PRODUCT, so one standard appears once per property
  it certifies and the standard-identifier column is not unique per row. TAPP building
  blocks reference these definitions via fragment $refs (schema.yaml#/$defs/<name>)
  so they resolve locally through the building-block register. The root only hosts
  $defs; it has no instantiable properties of its own.
type: object
$defs:
  epma_referenceMaterialIdentifier:
    title: Reference Material Identifier
    description: 'The registry or catalogue identifier of each reference material,
      where one exists: an IGSN, a certifying body''s catalogue number (NIST, IRMM,
      USGS) or a museum catalogue number (USNM). Where the material is also registered
      as a sample, give the same identifier as in Sample Persistent Identifier. Record
      ''None'' for an in-house material with no registered identifier.'
    type: object
    properties:
      '@id':
        const: ada:standardColumn/epmaTAPP/referenceMaterialIdentifier
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceMaterialIdentifier
      schema:name:
        const: Reference Material Identifier
      ada:dataType:
        const: string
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
  epma_referenceMaterialType:
    title: Reference Material Type
    description: The kind of material each reference material is (mineral, glass,
      metal, solution, gas or reference scale), with the mineral or phase name where
      it has one.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/epmaTAPP/referenceMaterialType
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceMaterialType
      schema:name:
        const: Reference Material Type
      ada:dataType:
        const: string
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
  epma_referenceValue:
    title: Reference Value
    description: The accepted value of each reported property for each reference material,
      as a number with its unit. Its uncertainty is recorded in Reference Value Uncertainty
      and its source in Reference Value Source.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/epmaTAPP/referenceValue
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValue
      schema:name:
        const: Reference Value
      ada:dataType:
        const: number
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
  epma_referenceValueSource:
    title: Reference Value Source
    description: The publication, compilation or certificate giving the accepted values
      used for each reference material, with a DOI where available. Where values for
      different properties of one material come from different sources, say which
      applies to which.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/epmaTAPP/referenceValueSource
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueSource
      schema:name:
        const: Reference Value Source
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
  epma_referenceValueUncertainty:
    title: Reference Value Uncertainty
    description: The uncertainty of each accepted value in Reference Value, in the
      same unit, at the level stated in Reference Value Uncertainty Basis.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/epmaTAPP/referenceValueUncertainty
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueUncertainty
      schema:name:
        const: Reference Value Uncertainty
      ada:dataType:
        const: number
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
  epma_referenceValueUncertaintyBasis:
    title: Reference Value Uncertainty Basis
    description: 'What the uncertainty in Reference Value Uncertainty represents:
      its coverage and how it was obtained.'
    type: object
    properties:
      '@id':
        const: ada:standardColumn/epmaTAPP/referenceValueUncertaintyBasis
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueUncertaintyBasis
      schema:name:
        const: Reference Value Uncertainty Basis
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: R
      schema:inDefinedTermSet:
        const:
          '@id': ada:vocab/reference-value-uncertainty-basis
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
  laMcicpmsUPb_referenceMaterialIdentifier:
    title: Reference Material Identifier
    description: 'The registry or catalogue identifier of each reference material,
      where one exists: an IGSN, a certifying body''s catalogue number (NIST, IRMM,
      USGS) or a museum catalogue number (USNM). Where the material is also registered
      as a sample, give the same identifier as in Sample Persistent Identifier. Record
      ''None'' for an in-house material with no registered identifier.'
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laMcicpmsUPbTAPP/referenceMaterialIdentifier
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceMaterialIdentifier
      schema:name:
        const: Reference Material Identifier
      ada:dataType:
        const: string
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
  laMcicpmsUPb_referenceMaterialType:
    title: Reference Material Type
    description: The kind of material each reference material is (mineral, glass,
      metal, solution, gas or reference scale), with the mineral or phase name where
      it has one.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laMcicpmsUPbTAPP/referenceMaterialType
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceMaterialType
      schema:name:
        const: Reference Material Type
      ada:dataType:
        const: string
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
  laMcicpmsUPb_referenceValue:
    title: Reference Value
    description: The accepted value of each reported property for each reference material,
      as a number with its unit. Its uncertainty is recorded in Reference Value Uncertainty
      and its source in Reference Value Source.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laMcicpmsUPbTAPP/referenceValue
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValue
      schema:name:
        const: Reference Value
      ada:dataType:
        const: number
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
  laMcicpmsUPb_referenceValueSource:
    title: Reference Value Source
    description: The publication, compilation or certificate giving the accepted values
      used for each reference material, with a DOI where available. Where values for
      different properties of one material come from different sources, say which
      applies to which.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laMcicpmsUPbTAPP/referenceValueSource
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueSource
      schema:name:
        const: Reference Value Source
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
  laMcicpmsUPb_referenceValueUncertainty:
    title: Reference Value Uncertainty
    description: The uncertainty of each accepted value in Reference Value, in the
      same unit, at the level stated in Reference Value Uncertainty Basis.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laMcicpmsUPbTAPP/referenceValueUncertainty
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueUncertainty
      schema:name:
        const: Reference Value Uncertainty
      ada:dataType:
        const: number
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
  laMcicpmsUPb_referenceValueUncertaintyBasis:
    title: Reference Value Uncertainty Basis
    description: 'What the uncertainty in Reference Value Uncertainty represents:
      its coverage and how it was obtained.'
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laMcicpmsUPbTAPP/referenceValueUncertaintyBasis
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueUncertaintyBasis
      schema:name:
        const: Reference Value Uncertainty Basis
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: R
      schema:inDefinedTermSet:
        const:
          '@id': ada:vocab/reference-value-uncertainty-basis
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
  laMcicpms_referenceMaterialIdentifier:
    title: Reference Material Identifier
    description: 'The registry or catalogue identifier of each reference material,
      where one exists: an IGSN, a certifying body''s catalogue number (NIST, IRMM,
      USGS) or a museum catalogue number (USNM). Where the material is also registered
      as a sample, give the same identifier as in Sample Persistent Identifier. Record
      ''None'' for an in-house material with no registered identifier.'
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laMcicpmsTAPP/referenceMaterialIdentifier
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceMaterialIdentifier
      schema:name:
        const: Reference Material Identifier
      ada:dataType:
        const: string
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
  laMcicpms_referenceMaterialType:
    title: Reference Material Type
    description: The kind of material each reference material is (mineral, glass,
      metal, solution, gas or reference scale), with the mineral or phase name where
      it has one.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laMcicpmsTAPP/referenceMaterialType
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceMaterialType
      schema:name:
        const: Reference Material Type
      ada:dataType:
        const: string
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
  laMcicpms_referenceValue:
    title: Reference Value
    description: The accepted value of each reported property for each reference material,
      as a number with its unit. Its uncertainty is recorded in Reference Value Uncertainty
      and its source in Reference Value Source.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laMcicpmsTAPP/referenceValue
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValue
      schema:name:
        const: Reference Value
      ada:dataType:
        const: number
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
  laMcicpms_referenceValueSource:
    title: Reference Value Source
    description: The publication, compilation or certificate giving the accepted values
      used for each reference material, with a DOI where available. Where values for
      different properties of one material come from different sources, say which
      applies to which.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laMcicpmsTAPP/referenceValueSource
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueSource
      schema:name:
        const: Reference Value Source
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
  laMcicpms_referenceValueUncertainty:
    title: Reference Value Uncertainty
    description: The uncertainty of each accepted value in Reference Value, in the
      same unit, at the level stated in Reference Value Uncertainty Basis.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laMcicpmsTAPP/referenceValueUncertainty
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueUncertainty
      schema:name:
        const: Reference Value Uncertainty
      ada:dataType:
        const: number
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
  laMcicpms_referenceValueUncertaintyBasis:
    title: Reference Value Uncertainty Basis
    description: 'What the uncertainty in Reference Value Uncertainty represents:
      its coverage and how it was obtained.'
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laMcicpmsTAPP/referenceValueUncertaintyBasis
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueUncertaintyBasis
      schema:name:
        const: Reference Value Uncertainty Basis
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: R
      schema:inDefinedTermSet:
        const:
          '@id': ada:vocab/reference-value-uncertainty-basis
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
  laQicpmsUPb_referenceMaterialIdentifier:
    title: Reference Material Identifier
    description: 'The registry or catalogue identifier of each reference material,
      where one exists: an IGSN, a certifying body''s catalogue number (NIST, IRMM,
      USGS) or a museum catalogue number (USNM). Where the material is also registered
      as a sample, give the same identifier as in Sample Persistent Identifier. Record
      ''None'' for an in-house material with no registered identifier.'
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laQicpmsUPbTAPP/referenceMaterialIdentifier
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceMaterialIdentifier
      schema:name:
        const: Reference Material Identifier
      ada:dataType:
        const: string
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
  laQicpmsUPb_referenceMaterialType:
    title: Reference Material Type
    description: The kind of material each reference material is (mineral, glass,
      metal, solution, gas or reference scale), with the mineral or phase name where
      it has one.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laQicpmsUPbTAPP/referenceMaterialType
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceMaterialType
      schema:name:
        const: Reference Material Type
      ada:dataType:
        const: string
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
  laQicpmsUPb_referenceValue:
    title: Reference Value
    description: The accepted value of each reported property for each reference material,
      as a number with its unit. Its uncertainty is recorded in Reference Value Uncertainty
      and its source in Reference Value Source.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laQicpmsUPbTAPP/referenceValue
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValue
      schema:name:
        const: Reference Value
      ada:dataType:
        const: number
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
  laQicpmsUPb_referenceValueSource:
    title: Reference Value Source
    description: The publication, compilation or certificate giving the accepted values
      used for each reference material, with a DOI where available. Where values for
      different properties of one material come from different sources, say which
      applies to which.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laQicpmsUPbTAPP/referenceValueSource
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueSource
      schema:name:
        const: Reference Value Source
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
  laQicpmsUPb_referenceValueUncertainty:
    title: Reference Value Uncertainty
    description: The uncertainty of each accepted value in Reference Value, in the
      same unit, at the level stated in Reference Value Uncertainty Basis.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laQicpmsUPbTAPP/referenceValueUncertainty
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueUncertainty
      schema:name:
        const: Reference Value Uncertainty
      ada:dataType:
        const: number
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
  laQicpmsUPb_referenceValueUncertaintyBasis:
    title: Reference Value Uncertainty Basis
    description: 'What the uncertainty in Reference Value Uncertainty represents:
      its coverage and how it was obtained.'
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laQicpmsUPbTAPP/referenceValueUncertaintyBasis
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueUncertaintyBasis
      schema:name:
        const: Reference Value Uncertainty Basis
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: R
      schema:inDefinedTermSet:
        const:
          '@id': ada:vocab/reference-value-uncertainty-basis
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
  laQicpms_referenceMaterialIdentifier:
    title: Reference Material Identifier
    description: 'The registry or catalogue identifier of each reference material,
      where one exists: an IGSN, a certifying body''s catalogue number (NIST, IRMM,
      USGS) or a museum catalogue number (USNM). Where the material is also registered
      as a sample, give the same identifier as in Sample Persistent Identifier. Record
      ''None'' for an in-house material with no registered identifier.'
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laQicpmsTAPP/referenceMaterialIdentifier
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceMaterialIdentifier
      schema:name:
        const: Reference Material Identifier
      ada:dataType:
        const: string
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
  laQicpms_referenceMaterialType:
    title: Reference Material Type
    description: The kind of material each reference material is (mineral, glass,
      metal, solution, gas or reference scale), with the mineral or phase name where
      it has one.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laQicpmsTAPP/referenceMaterialType
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceMaterialType
      schema:name:
        const: Reference Material Type
      ada:dataType:
        const: string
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
  laQicpms_referenceValue:
    title: Reference Value
    description: The accepted value of each reported property for each reference material,
      as a number with its unit. Its uncertainty is recorded in Reference Value Uncertainty
      and its source in Reference Value Source.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laQicpmsTAPP/referenceValue
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValue
      schema:name:
        const: Reference Value
      ada:dataType:
        const: number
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
  laQicpms_referenceValueSource:
    title: Reference Value Source
    description: The publication, compilation or certificate giving the accepted values
      used for each reference material, with a DOI where available. Where values for
      different properties of one material come from different sources, say which
      applies to which.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laQicpmsTAPP/referenceValueSource
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueSource
      schema:name:
        const: Reference Value Source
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
  laQicpms_referenceValueUncertainty:
    title: Reference Value Uncertainty
    description: The uncertainty of each accepted value in Reference Value, in the
      same unit, at the level stated in Reference Value Uncertainty Basis.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laQicpmsTAPP/referenceValueUncertainty
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueUncertainty
      schema:name:
        const: Reference Value Uncertainty
      ada:dataType:
        const: number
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
  laQicpms_referenceValueUncertaintyBasis:
    title: Reference Value Uncertainty Basis
    description: 'What the uncertainty in Reference Value Uncertainty represents:
      its coverage and how it was obtained.'
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laQicpmsTAPP/referenceValueUncertaintyBasis
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueUncertaintyBasis
      schema:name:
        const: Reference Value Uncertainty Basis
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: R
      schema:inDefinedTermSet:
        const:
          '@id': ada:vocab/reference-value-uncertainty-basis
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
  laSficpmsUPb_referenceMaterialIdentifier:
    title: Reference Material Identifier
    description: 'The registry or catalogue identifier of each reference material,
      where one exists: an IGSN, a certifying body''s catalogue number (NIST, IRMM,
      USGS) or a museum catalogue number (USNM). Where the material is also registered
      as a sample, give the same identifier as in Sample Persistent Identifier. Record
      ''None'' for an in-house material with no registered identifier.'
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laSficpmsUPbTAPP/referenceMaterialIdentifier
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceMaterialIdentifier
      schema:name:
        const: Reference Material Identifier
      ada:dataType:
        const: string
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
  laSficpmsUPb_referenceMaterialType:
    title: Reference Material Type
    description: The kind of material each reference material is (mineral, glass,
      metal, solution, gas or reference scale), with the mineral or phase name where
      it has one.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laSficpmsUPbTAPP/referenceMaterialType
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceMaterialType
      schema:name:
        const: Reference Material Type
      ada:dataType:
        const: string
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
  laSficpmsUPb_referenceValue:
    title: Reference Value
    description: The accepted value of each reported property for each reference material,
      as a number with its unit. Its uncertainty is recorded in Reference Value Uncertainty
      and its source in Reference Value Source.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laSficpmsUPbTAPP/referenceValue
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValue
      schema:name:
        const: Reference Value
      ada:dataType:
        const: number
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
  laSficpmsUPb_referenceValueSource:
    title: Reference Value Source
    description: The publication, compilation or certificate giving the accepted values
      used for each reference material, with a DOI where available. Where values for
      different properties of one material come from different sources, say which
      applies to which.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laSficpmsUPbTAPP/referenceValueSource
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueSource
      schema:name:
        const: Reference Value Source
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
  laSficpmsUPb_referenceValueUncertainty:
    title: Reference Value Uncertainty
    description: The uncertainty of each accepted value in Reference Value, in the
      same unit, at the level stated in Reference Value Uncertainty Basis.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laSficpmsUPbTAPP/referenceValueUncertainty
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueUncertainty
      schema:name:
        const: Reference Value Uncertainty
      ada:dataType:
        const: number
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
  laSficpmsUPb_referenceValueUncertaintyBasis:
    title: Reference Value Uncertainty Basis
    description: 'What the uncertainty in Reference Value Uncertainty represents:
      its coverage and how it was obtained.'
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laSficpmsUPbTAPP/referenceValueUncertaintyBasis
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueUncertaintyBasis
      schema:name:
        const: Reference Value Uncertainty Basis
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: R
      schema:inDefinedTermSet:
        const:
          '@id': ada:vocab/reference-value-uncertainty-basis
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
  laSficpms_referenceMaterialIdentifier:
    title: Reference Material Identifier
    description: 'The registry or catalogue identifier of each reference material,
      where one exists: an IGSN, a certifying body''s catalogue number (NIST, IRMM,
      USGS) or a museum catalogue number (USNM). Where the material is also registered
      as a sample, give the same identifier as in Sample Persistent Identifier. Record
      ''None'' for an in-house material with no registered identifier.'
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laSficpmsTAPP/referenceMaterialIdentifier
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceMaterialIdentifier
      schema:name:
        const: Reference Material Identifier
      ada:dataType:
        const: string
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
  laSficpms_referenceMaterialType:
    title: Reference Material Type
    description: The kind of material each reference material is (mineral, glass,
      metal, solution, gas or reference scale), with the mineral or phase name where
      it has one.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laSficpmsTAPP/referenceMaterialType
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceMaterialType
      schema:name:
        const: Reference Material Type
      ada:dataType:
        const: string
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
  laSficpms_referenceValue:
    title: Reference Value
    description: The accepted value of each reported property for each reference material,
      as a number with its unit. Its uncertainty is recorded in Reference Value Uncertainty
      and its source in Reference Value Source.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laSficpmsTAPP/referenceValue
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValue
      schema:name:
        const: Reference Value
      ada:dataType:
        const: number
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
  laSficpms_referenceValueSource:
    title: Reference Value Source
    description: The publication, compilation or certificate giving the accepted values
      used for each reference material, with a DOI where available. Where values for
      different properties of one material come from different sources, say which
      applies to which.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laSficpmsTAPP/referenceValueSource
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueSource
      schema:name:
        const: Reference Value Source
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
  laSficpms_referenceValueUncertainty:
    title: Reference Value Uncertainty
    description: The uncertainty of each accepted value in Reference Value, in the
      same unit, at the level stated in Reference Value Uncertainty Basis.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laSficpmsTAPP/referenceValueUncertainty
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueUncertainty
      schema:name:
        const: Reference Value Uncertainty
      ada:dataType:
        const: number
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
  laSficpms_referenceValueUncertaintyBasis:
    title: Reference Value Uncertainty Basis
    description: 'What the uncertainty in Reference Value Uncertainty represents:
      its coverage and how it was obtained.'
    type: object
    properties:
      '@id':
        const: ada:standardColumn/laSficpmsTAPP/referenceValueUncertaintyBasis
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueUncertaintyBasis
      schema:name:
        const: Reference Value Uncertainty Basis
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: R
      schema:inDefinedTermSet:
        const:
          '@id': ada:vocab/reference-value-uncertainty-basis
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
  semComposition_referenceMaterialIdentifier:
    title: Reference Material Identifier
    description: 'The registry or catalogue identifier of each reference material,
      where one exists: an IGSN, a certifying body''s catalogue number (NIST, IRMM,
      USGS) or a museum catalogue number (USNM). Where the material is also registered
      as a sample, give the same identifier as in Sample Persistent Identifier. Record
      ''None'' for an in-house material with no registered identifier.'
    type: object
    properties:
      '@id':
        const: ada:standardColumn/semCompositionTAPP/referenceMaterialIdentifier
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceMaterialIdentifier
      schema:name:
        const: Reference Material Identifier
      ada:dataType:
        const: string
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
  semComposition_referenceMaterialType:
    title: Reference Material Type
    description: The kind of material each reference material is (mineral, glass,
      metal, solution, gas or reference scale), with the mineral or phase name where
      it has one.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/semCompositionTAPP/referenceMaterialType
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceMaterialType
      schema:name:
        const: Reference Material Type
      ada:dataType:
        const: string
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
  semComposition_referenceValue:
    title: Reference Value
    description: The accepted value of each reported property for each reference material,
      as a number with its unit. Its uncertainty is recorded in Reference Value Uncertainty
      and its source in Reference Value Source.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/semCompositionTAPP/referenceValue
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValue
      schema:name:
        const: Reference Value
      ada:dataType:
        const: number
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
  semComposition_referenceValueSource:
    title: Reference Value Source
    description: The publication, compilation or certificate giving the accepted values
      used for each reference material, with a DOI where available. Where values for
      different properties of one material come from different sources, say which
      applies to which.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/semCompositionTAPP/referenceValueSource
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueSource
      schema:name:
        const: Reference Value Source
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
  semComposition_referenceValueUncertainty:
    title: Reference Value Uncertainty
    description: The uncertainty of each accepted value in Reference Value, in the
      same unit, at the level stated in Reference Value Uncertainty Basis.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/semCompositionTAPP/referenceValueUncertainty
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueUncertainty
      schema:name:
        const: Reference Value Uncertainty
      ada:dataType:
        const: number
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
  semComposition_referenceValueUncertaintyBasis:
    title: Reference Value Uncertainty Basis
    description: 'What the uncertainty in Reference Value Uncertainty represents:
      its coverage and how it was obtained.'
    type: object
    properties:
      '@id':
        const: ada:standardColumn/semCompositionTAPP/referenceValueUncertaintyBasis
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueUncertaintyBasis
      schema:name:
        const: Reference Value Uncertainty Basis
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: R
      schema:inDefinedTermSet:
        const:
          '@id': ada:vocab/reference-value-uncertainty-basis
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
  sem_referenceMaterialIdentifier:
    title: Reference Material Identifier
    description: 'The registry or catalogue identifier of each reference material,
      where one exists: an IGSN, a certifying body''s catalogue number (NIST, IRMM,
      USGS) or a museum catalogue number (USNM). Where the material is also registered
      as a sample, give the same identifier as in Sample Persistent Identifier. Record
      ''None'' for an in-house material with no registered identifier.'
    type: object
    properties:
      '@id':
        const: ada:standardColumn/semTAPP/referenceMaterialIdentifier
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceMaterialIdentifier
      schema:name:
        const: Reference Material Identifier
      ada:dataType:
        const: string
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
  sem_referenceMaterialType:
    title: Reference Material Type
    description: The kind of material each reference material is (mineral, glass,
      metal, solution, gas or reference scale), with the mineral or phase name where
      it has one.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/semTAPP/referenceMaterialType
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceMaterialType
      schema:name:
        const: Reference Material Type
      ada:dataType:
        const: string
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
  sem_referenceValue:
    title: Reference Value
    description: The accepted value of each reported property for each reference material,
      as a number with its unit. Its uncertainty is recorded in Reference Value Uncertainty
      and its source in Reference Value Source.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/semTAPP/referenceValue
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValue
      schema:name:
        const: Reference Value
      ada:dataType:
        const: number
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
  sem_referenceValueSource:
    title: Reference Value Source
    description: The publication, compilation or certificate giving the accepted values
      used for each reference material, with a DOI where available. Where values for
      different properties of one material come from different sources, say which
      applies to which.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/semTAPP/referenceValueSource
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueSource
      schema:name:
        const: Reference Value Source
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
  sem_referenceValueUncertainty:
    title: Reference Value Uncertainty
    description: The uncertainty of each accepted value in Reference Value, in the
      same unit, at the level stated in Reference Value Uncertainty Basis.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/semTAPP/referenceValueUncertainty
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueUncertainty
      schema:name:
        const: Reference Value Uncertainty
      ada:dataType:
        const: number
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
  sem_referenceValueUncertaintyBasis:
    title: Reference Value Uncertainty Basis
    description: 'What the uncertainty in Reference Value Uncertainty represents:
      its coverage and how it was obtained.'
    type: object
    properties:
      '@id':
        const: ada:standardColumn/semTAPP/referenceValueUncertaintyBasis
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueUncertaintyBasis
      schema:name:
        const: Reference Value Uncertainty Basis
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: R
      schema:inDefinedTermSet:
        const:
          '@id': ada:vocab/reference-value-uncertainty-basis
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
  solutionMcicpms_referenceMaterialIdentifier:
    title: Reference Material Identifier
    description: 'The registry or catalogue identifier of each reference material,
      where one exists: an IGSN, a certifying body''s catalogue number (NIST, IRMM,
      USGS) or a museum catalogue number (USNM). Where the material is also registered
      as a sample, give the same identifier as in Sample Persistent Identifier. Record
      ''None'' for an in-house material with no registered identifier.'
    type: object
    properties:
      '@id':
        const: ada:standardColumn/solutionMcicpmsTAPP/referenceMaterialIdentifier
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceMaterialIdentifier
      schema:name:
        const: Reference Material Identifier
      ada:dataType:
        const: string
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
  solutionMcicpms_referenceMaterialType:
    title: Reference Material Type
    description: The kind of material each reference material is (mineral, glass,
      metal, solution, gas or reference scale), with the mineral or phase name where
      it has one.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/solutionMcicpmsTAPP/referenceMaterialType
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceMaterialType
      schema:name:
        const: Reference Material Type
      ada:dataType:
        const: string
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
  solutionMcicpms_referenceValue:
    title: Reference Value
    description: The accepted value of each reported property for each reference material,
      as a number with its unit. Its uncertainty is recorded in Reference Value Uncertainty
      and its source in Reference Value Source.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/solutionMcicpmsTAPP/referenceValue
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValue
      schema:name:
        const: Reference Value
      ada:dataType:
        const: number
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
  solutionMcicpms_referenceValueSource:
    title: Reference Value Source
    description: The publication, compilation or certificate giving the accepted values
      used for each reference material, with a DOI where available. Where values for
      different properties of one material come from different sources, say which
      applies to which.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/solutionMcicpmsTAPP/referenceValueSource
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueSource
      schema:name:
        const: Reference Value Source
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
  solutionMcicpms_referenceValueUncertainty:
    title: Reference Value Uncertainty
    description: The uncertainty of each accepted value in Reference Value, in the
      same unit, at the level stated in Reference Value Uncertainty Basis.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/solutionMcicpmsTAPP/referenceValueUncertainty
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueUncertainty
      schema:name:
        const: Reference Value Uncertainty
      ada:dataType:
        const: number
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
  solutionMcicpms_referenceValueUncertaintyBasis:
    title: Reference Value Uncertainty Basis
    description: 'What the uncertainty in Reference Value Uncertainty represents:
      its coverage and how it was obtained.'
    type: object
    properties:
      '@id':
        const: ada:standardColumn/solutionMcicpmsTAPP/referenceValueUncertaintyBasis
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueUncertaintyBasis
      schema:name:
        const: Reference Value Uncertainty Basis
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: R
      schema:inDefinedTermSet:
        const:
          '@id': ada:vocab/reference-value-uncertainty-basis
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
  solutionQicpms_referenceMaterialIdentifier:
    title: Reference Material Identifier
    description: 'The registry or catalogue identifier of each reference material,
      where one exists: an IGSN, a certifying body''s catalogue number (NIST, IRMM,
      USGS) or a museum catalogue number (USNM). Where the material is also registered
      as a sample, give the same identifier as in Sample Persistent Identifier. Record
      ''None'' for an in-house material with no registered identifier.'
    type: object
    properties:
      '@id':
        const: ada:standardColumn/solutionQicpmsTAPP/referenceMaterialIdentifier
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceMaterialIdentifier
      schema:name:
        const: Reference Material Identifier
      ada:dataType:
        const: string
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
  solutionQicpms_referenceMaterialType:
    title: Reference Material Type
    description: The kind of material each reference material is (mineral, glass,
      metal, solution, gas or reference scale), with the mineral or phase name where
      it has one.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/solutionQicpmsTAPP/referenceMaterialType
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceMaterialType
      schema:name:
        const: Reference Material Type
      ada:dataType:
        const: string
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
  solutionQicpms_referenceValue:
    title: Reference Value
    description: The accepted value of each reported property for each reference material,
      as a number with its unit. Its uncertainty is recorded in Reference Value Uncertainty
      and its source in Reference Value Source.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/solutionQicpmsTAPP/referenceValue
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValue
      schema:name:
        const: Reference Value
      ada:dataType:
        const: number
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
  solutionQicpms_referenceValueSource:
    title: Reference Value Source
    description: The publication, compilation or certificate giving the accepted values
      used for each reference material, with a DOI where available. Where values for
      different properties of one material come from different sources, say which
      applies to which.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/solutionQicpmsTAPP/referenceValueSource
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueSource
      schema:name:
        const: Reference Value Source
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
  solutionQicpms_referenceValueUncertainty:
    title: Reference Value Uncertainty
    description: The uncertainty of each accepted value in Reference Value, in the
      same unit, at the level stated in Reference Value Uncertainty Basis.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/solutionQicpmsTAPP/referenceValueUncertainty
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueUncertainty
      schema:name:
        const: Reference Value Uncertainty
      ada:dataType:
        const: number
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
  solutionQicpms_referenceValueUncertaintyBasis:
    title: Reference Value Uncertainty Basis
    description: 'What the uncertainty in Reference Value Uncertainty represents:
      its coverage and how it was obtained.'
    type: object
    properties:
      '@id':
        const: ada:standardColumn/solutionQicpmsTAPP/referenceValueUncertaintyBasis
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueUncertaintyBasis
      schema:name:
        const: Reference Value Uncertainty Basis
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: R
      schema:inDefinedTermSet:
        const:
          '@id': ada:vocab/reference-value-uncertainty-basis
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
  solutionSficpms_referenceMaterialIdentifier:
    title: Reference Material Identifier
    description: 'The registry or catalogue identifier of each reference material,
      where one exists: an IGSN, a certifying body''s catalogue number (NIST, IRMM,
      USGS) or a museum catalogue number (USNM). Where the material is also registered
      as a sample, give the same identifier as in Sample Persistent Identifier. Record
      ''None'' for an in-house material with no registered identifier.'
    type: object
    properties:
      '@id':
        const: ada:standardColumn/solutionSficpmsTAPP/referenceMaterialIdentifier
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceMaterialIdentifier
      schema:name:
        const: Reference Material Identifier
      ada:dataType:
        const: string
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
  solutionSficpms_referenceMaterialType:
    title: Reference Material Type
    description: The kind of material each reference material is (mineral, glass,
      metal, solution, gas or reference scale), with the mineral or phase name where
      it has one.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/solutionSficpmsTAPP/referenceMaterialType
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceMaterialType
      schema:name:
        const: Reference Material Type
      ada:dataType:
        const: string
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
  solutionSficpms_referenceValue:
    title: Reference Value
    description: The accepted value of each reported property for each reference material,
      as a number with its unit. Its uncertainty is recorded in Reference Value Uncertainty
      and its source in Reference Value Source.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/solutionSficpmsTAPP/referenceValue
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValue
      schema:name:
        const: Reference Value
      ada:dataType:
        const: number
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
  solutionSficpms_referenceValueSource:
    title: Reference Value Source
    description: The publication, compilation or certificate giving the accepted values
      used for each reference material, with a DOI where available. Where values for
      different properties of one material come from different sources, say which
      applies to which.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/solutionSficpmsTAPP/referenceValueSource
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueSource
      schema:name:
        const: Reference Value Source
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
  solutionSficpms_referenceValueUncertainty:
    title: Reference Value Uncertainty
    description: The uncertainty of each accepted value in Reference Value, in the
      same unit, at the level stated in Reference Value Uncertainty Basis.
    type: object
    properties:
      '@id':
        const: ada:standardColumn/solutionSficpmsTAPP/referenceValueUncertainty
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueUncertainty
      schema:name:
        const: Reference Value Uncertainty
      ada:dataType:
        const: number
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
  solutionSficpms_referenceValueUncertaintyBasis:
    title: Reference Value Uncertainty Basis
    description: 'What the uncertainty in Reference Value Uncertainty represents:
      its coverage and how it was obtained.'
    type: object
    properties:
      '@id':
        const: ada:standardColumn/solutionSficpmsTAPP/referenceValueUncertaintyBasis
      '@type':
        const:
        - schema:PropertyValueSpecification
      schema:valueName:
        const: referenceValueUncertaintyBasis
      schema:name:
        const: Reference Value Uncertainty Basis
      ada:dataType:
        const: string
      schema:readonlyValue:
        const: false
      ada:tier:
        const: R
      schema:inDefinedTermSet:
        const:
          '@id': ada:vocab/reference-value-uncertainty-basis
      schema:defaultValue:
        type: string
    required:
    - '@id'
    - '@type'
    - schema:valueName
    - schema:name
    - ada:dataType
x-bblocks-metadata:
  itemIdentifier: ogch.registry.standardColumns
  register: https://amds-ldeo.github.io/geochemBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-18'

```

Links to the schema:

* YAML version: [schema.yaml](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/registry/standardColumns/schema.json)
* JSON version: [schema.json](https://amds-ldeo.github.io/geochemBuildingBlocks/build/annotated/registry/standardColumns/schema.yaml)

## Sources

* [ADA Metadata Schema v3](https://github.com/amds-ldeo/metadata)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/amds-ldeo/geochemBuildingBlocks](https://github.com/amds-ldeo/geochemBuildingBlocks)
* Path: `_sources/registry/standardColumns`

