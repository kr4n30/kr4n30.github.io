import type { Element, ElementContent, Root, RootContent, Text } from 'hast';
import { site } from '../config/site';

/**
 * Variables que los textos legales en Markdown pueden usar como {{clave}}.
 * Así los datos del titular viven solo en src/config/site.ts.
 */
const vars: Record<string, string> = {
  name: site.name,
  url: site.url,
  domain: new URL(site.url).host,
  email: site.email,
  'owner.name': site.owner.name,
  'owner.taxId': site.owner.taxId,
  'owner.address': site.owner.address,
  'owner.registry': site.owner.registry ?? '—',
};

const VAR_RE = /\{\{\s*([\w.]+)\s*\}\}/g;
export const replaceVars = (value: string): string =>
  value.replace(VAR_RE, (match, key: string) => vars[key] ?? match);

function walk(node: Root | Element): void {
  for (const child of node.children) {
    if (child.type === 'text') {
      (child as Text).value = replaceVars(child.value);
    } else if (child.type === 'element') {
      for (const [prop, value] of Object.entries(child.properties)) {
        if (typeof value === 'string') child.properties[prop] = replaceVars(value);
      }
      walk(child);
    }
  }
}

/** Sustituye {{clave}} en textos y atributos (p. ej. href="mailto:{{email}}"). */
export function rehypeSiteVars() {
  return (tree: Root): void => {
    walk(tree);
  };
}

const textOf = (node: ElementContent | RootContent): string => {
  if (node.type === 'text') return node.value;
  if (node.type === 'element') return node.children.map(textOf).join('');
  return '';
};

/** Slug estable y legible: «3. Bases legales» → «bases-legales». */
const slugify = (text: string): string =>
  text
    .normalize('NFD')
    .replace(/[̀-ͯ]/g, '')
    .toLowerCase()
    .replace(/^\s*\d+[.)]?\s*/, '')
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-|-$/g, '');

/**
 * Las tablas anchas se desplazan dentro de una región enfocable con teclado
 * (WCAG 2.1.1; regla axe scrollable-region-focusable) y con nombre accesible.
 */
function wrapTable(node: ElementContent): ElementContent {
  if (node.type !== 'element' || node.tagName !== 'table') return node;
  const headers: string[] = [];
  const collect = (n: ElementContent): void => {
    if (n.type !== 'element') return;
    if (n.tagName === 'th') headers.push(textOf(n).trim());
    else n.children.forEach(collect);
  };
  collect(node);
  return {
    type: 'element',
    tagName: 'div',
    properties: {
      className: ['table-wrap'],
      role: 'region',
      tabIndex: 0,
      ariaLabel: headers.filter(Boolean).join(' · ') || 'Tabla',
    },
    children: [node],
  };
}

/**
 * Envuelve cada h2 y su contenido en <section class="glass-card legal-section">,
 * le pone un id estable y añade un enlace de ancla accesible.
 */
export function rehypeLegalSections() {
  return (tree: Root): void => {
    const out: RootContent[] = [];
    let current: Element | null = null;
    const used = new Set<string>();

    for (const node of tree.children) {
      if (node.type === 'element' && node.tagName === 'h2') {
        const title = textOf(node).trim();
        let id = slugify(title) || 'seccion';
        for (let n = 2; used.has(id); n += 1) id = `${slugify(title)}-${n}`;
        used.add(id);

        node.properties = { ...node.properties, id };
        node.children = [
          ...node.children,
          {
            type: 'element',
            tagName: 'a',
            properties: { className: ['anchor'], href: `#${id}`, ariaHidden: 'true', tabIndex: -1 },
            children: [{ type: 'text', value: '#' }],
          },
        ];
        current = {
          type: 'element',
          tagName: 'section',
          properties: { className: ['glass-card', 'legal-section'], ariaLabelledBy: id },
          children: [node],
        };
        out.push(current);
      } else if (current && node.type !== 'doctype') {
        current.children.push(wrapTable(node as ElementContent));
      } else {
        out.push(node.type === 'element' ? wrapTable(node) : node);
      }
    }
    tree.children = out;
  };
}
