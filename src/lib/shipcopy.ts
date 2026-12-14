import { all } from './data';
// Her own shipping / international wording, verbatim, taken from each product description (same rules as the product page buy box).
// Shared by the checkout draft (/checkout/) and the per-item handoff page (/checkout/handoff/).
export const lines: string[] = [];
export const kinds: string[] = [];
export const byPid: Record<string, number[]> = {};
const add = (pid: number, text: string, kind: string) => {
  let k = lines.indexOf(text);
  if (k < 0) { lines.push(text); kinds.push(kind); k = lines.length - 1; }
  (byPid[pid] ||= []).push(k);
};
for (const p of all) {
  const d = p.description || '';
  if (/This piece comes with free shipping!/i.test(d)) add(p.id, 'This piece comes with free shipping!', 's');
  else if (/This item has free shipping!/i.test(d)) add(p.id, 'This item has free shipping!', 's');
  if (/Items will be shipped within 5-6 business days of the order being placed/i.test(d)) add(p.id, 'Items will be shipped within 5-6 business days of the order being placed.', 's');
  if (/All pieces can be shipped internationally!/i.test(d)) add(p.id, 'All pieces can be shipped internationally! There will be additional fees – please email me at julia@juliaesdaileart.com for a shipping estimate prior to purchasing.', 'i');
  else if (/not available for international purchase via my website/i.test(d)) add(p.id, 'This item is not available for international purchase via my website, however I do ship internationally! Please contact me at julia@juliaesdaileart.com to purchase as shipping costs will be added to the item.', 'i');
  else if (/For international shipping please contact me/i.test(d)) add(p.id, 'For international shipping please contact me at julia@juliaesdaileart.com to calculate shipping costs prior to purchase.', 'i');
}
// Products whose own wording says free shipping.
export const freePids: number[] = all.filter((p) => /This piece comes with free shipping!|This item has free shipping!/i.test(p.description || '')).map((p) => p.id);
