import products from '../data/products.json';
import images from '../data/images.json';
export type Product = (typeof products)[number];
export const BASE = import.meta.env.BASE_URL.endsWith('/') ? import.meta.env.BASE_URL : import.meta.env.BASE_URL + '/';
export const url = (p = '') => BASE + p.replace(/^\//, '');
export const COLLECTIONS: { key: string; label: string; blurb: string; test: (p: Product) => boolean }[] = [
  { key: 'coast', label: 'Big Sur & the Coast', blurb: 'Headlands, coves and the light on the Pacific.', test: (p) => p.collections.includes('coast') },
  { key: 'sunsets', label: 'Sunsets & Golden Hour', blurb: 'Dusk skies, last rays and evening glow.', test: (p) => p.collections.includes('sunsets') },
  { key: 'marine', label: 'Marine Life', blurb: 'Seals, sharks, crabs and creatures of the deep.', test: (p) => p.collections.includes('marine') },
  { key: 'birds', label: 'Birds & Wildlife', blurb: 'Owls, raptors, songbirds and butterflies.', test: (p) => p.collections.includes('birds') },
  { key: 'florals', label: 'Florals & Lupine', blurb: 'Spring blooms, lupine fields and flowers.', test: (p) => p.collections.includes('florals') },
  { key: 'forests', label: 'Redwoods & Forests', blurb: 'Tall trees, rivers and forest paths.', test: (p) => p.collections.includes('forests') },
  { key: 'minis', label: 'Minis & Koi', blurb: 'Small 5×5″ original paintings, including the koi mini.', test: (p) => p.collections.includes('minis') },
  { key: 'originals', label: 'Originals', blurb: 'One-of-a-kind original paintings.', test: (p) => p.kind === 'original' },
  { key: 'prints', label: 'Prints', blurb: 'Giclée prints in several sizes.', test: (p) => p.kind === 'print' },
  { key: 'cards', label: 'Cards & Stickers', blurb: 'Greeting card sets and stickers.', test: (p) => p.kind === 'cards' || p.kind === 'sticker' },
];
export const collectionsOf = (p: Product) => COLLECTIONS.filter((c) => c.test(p));
export const KIND: Record<string, string> = { print: 'Print', original: 'Original painting', cards: 'Greeting cards', sticker: 'Sticker' };
export const money = (n: number | null) => (n == null ? '' : '$' + (Number.isInteger(n) ? n.toFixed(0) : n.toFixed(2)));
export const priceLabel = (p: Product) => (p.priceMin === p.priceMax ? money(p.priceMin) : money(p.priceMin) + ' – ' + money(p.priceMax));
type Meta = { w?: number; h?: number; widths?: number[]; missing?: boolean };
const IM = images as Record<string, Meta>;
export function img(file: string) {
  const m = IM[file];
  if (!m || !m.widths) return null;
  const set = (ext: string) => m.widths!.map((w) => url('img/' + file + '-' + w + '.' + ext) + ' ' + w + 'w').join(', ');
  const mid = m.widths.includes(800) ? 800 : m.widths[m.widths.length - 1];
  return { avif: set('avif'), webp: set('webp'), src: url('img/' + file + '-' + mid + '.webp'), w: m.w!, h: m.h!, largest: url('img/' + file + '-' + m.widths[m.widths.length - 1] + '.webp'), og: url('img/' + file + '-' + (m.widths.includes(1200) ? 1200 : m.widths[m.widths.length - 1]) + '.webp') };
}
export const altFor = (p: Product, i: number) => {
  const what = p.medium ? p.medium.toLowerCase() : KIND[p.kind].toLowerCase();
  const n = p.images.length;
  return `${p.title} by Julia Esdaile – ${what}${n > 1 ? `, photo ${i + 1} of ${n}` : ''}`;
};
export const visibleImages = (p: Product) => p.images.filter((i) => img(i.file));
export const all = products as Product[];
