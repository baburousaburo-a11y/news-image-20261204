// news-image-20261204 entry: a one-day newspaper front page for Friday 4 December 2026.
//
// The picture is drawn by draw.py (Pillow, system fonts) into entry.png next to
// this file; this program only copies it to the grader's output directory, so the
// entry runs with no network and no dependencies beyond the Node standard library.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, fstatSync, openSync, readSync, closeSync } from 'node:fs';
import { join } from 'node:path';

const SRC = new URL('./entry.png', import.meta.url);
const DEST = join(process.env.MAKEFUN_OUTPUT_DIR ?? '/output', 'entry.png');

copyFileSync(SRC, DEST);
console.log(`entry.png -> ${DEST}`);

// Local guardrail check: the gate refuses a picture over 1 MiB or over 1024x1024,
// or one that is not a PNG/JPEG at all. Report any breach on stderr so a local
// run shows it before submission; the copy above still happens either way.
for (const line of gateRefusals(SRC)) console.error(line);

/** Every gate limit the picture at `file` breaches, as human-readable lines. */
function gateRefusals(file: URL): string[] {
  const fd = openSync(file, 'r');
  let size: number;
  let head: Buffer;
  try {
    size = fstatSync(fd).size;
    head = Buffer.alloc(Math.min(size, 1024 * 1024));
    head = head.subarray(0, readSync(fd, head, 0, head.length, 0));
  } finally {
    closeSync(fd);
  }
  const name = file.pathname.slice(file.pathname.lastIndexOf('/') + 1);
  const dims = pngDims(head);
  const found: string[] = [];
  if (size > 1048576) found.push(`picture cap: ${name} is ${size} bytes (max 1048576)`);
  if (dims === null) found.push(`picture: ${name} does not start with a PNG signature`);
  else if (dims.width > 1024 || dims.height > 1024) {
    found.push(`picture cap: ${name} is ${dims.width}x${dims.height} pixels (max 1024x1024)`);
  }
  if (found.length === 0) return [];
  const facts = dims === null ? `${size} bytes` : `${size} bytes, ${dims.width}x${dims.height} pixels`;
  return [`main.ts: copied ${name} (${facts}), but the gate refuses it:`, ...found.map((l) => `  ${l}`)];
}

/** Width and height from a PNG's IHDR chunk, or null when not a PNG. */
function pngDims(b: Uint8Array): { width: number; height: number } | null {
  const sig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length < 24 || !sig.every((v, i) => b[i] === v)) return null;
  if (String.fromCharCode(...b.subarray(12, 16)) !== 'IHDR') return null;
  const u32 = (at: number): number =>
    ((b[at]! << 24) | (b[at + 1]! << 16) | (b[at + 2]! << 8) | b[at + 3]!) >>> 0;
  return { width: u32(16), height: u32(20) };
}
