/** @type {import('stylelint').Config} */
export default {
  extends: ['stylelint-config-standard'],
  rules: {
    // Nombres BEM (bloque__elemento--modificador).
    'selector-class-pattern': [
      '^[a-z][a-z0-9]*(-[a-z0-9]+)*(__[a-z0-9]+(-[a-z0-9]+)*)?(--[a-z0-9]+(-[a-z0-9]+)*)?$',
      { message: 'Usa BEM en minúsculas: bloque__elemento--modificador' },
    ],
    'custom-property-pattern': null,
    'import-notation': 'url',
    // Prefijos necesarios para Safari (background-clip: text, text-size-adjust).
    'property-no-vendor-prefix': [true, { ignoreProperties: ['background-clip', 'text-size-adjust'] }],
    // Duplicado intencionado: color de respaldo + sintaxis de color relativo.
    'declaration-block-no-duplicate-properties': [
      true,
      { ignore: ['consecutive-duplicates-with-different-syntaxes'] },
    ],
    'no-descending-specificity': null,
  },
};
