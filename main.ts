// Friday 4 December 2026 — the world in one image (Node 22, standard library only).
// The picture is drawn by draw.py (PIL, no network, no photos) into entry.png
// beside this file; this program copies it to the output directory.
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync } from 'node:fs';
import { closeSync, fstatSync, openSync, readSync } from 'node:fs';
import { join } from 'node:path';

const ENTRY = new URL('./entry.png', import.meta.url);
const OUT = join(process.env.MAKEFUN_OUTPUT_DIR ?? '/output', 'entry.png');

copyFileSync(ENTRY, OUT);

// Gate limits (from the kit): at most 1 MiB, at most 1024x1024. This program
// copies either way, but it names on stderr each limit entry.png is past, so
// a local run shows a problem before submission.
for (const line of gateNotes(ENTRY)) console.error(line);

/** One line naming the picture, then one line per gate limit it is past. */
function gateNotes(file: URL): string[] {
  const fd = openSync(file, 'r');
  let size: number;
  let head: Buffer;
  try {
    size = fstatSync(fd).size;
    head = Buffer.alloc(Math.min(size, 4 * 1024 * 1024));
    head = head.subarray(0, readSync(fd, head, 0, head.length, 0));
  } finally {
    closeSync(fd);
  }
  const name = file.pathname.slice(file.pathname.lastIndexOf('/') + 1);
  const dims = imageDims(head);
  const bad: string[] = [];
  if (size > 1048576) bad.push(`picture cap: ${name} is ${size.toLocaleString('en-US')} bytes (max 1,048,576)`);
  if (dims === null) bad.push(`picture: ${name} is neither a PNG nor a JPEG whose size can be read`);
  else if (dims.w > 1024 || dims.h > 1024) bad.push(`picture cap: ${name} is ${dims.w}x${dims.h} pixels (max 1024x1024)`);
  if (bad.length === 0) return [];
  const facts = dims === null ? `${size.toLocaleString('en-US')} bytes` : `${size.toLocaleString('en-US')} bytes, ${dims.w}x${dims.h} pixels`;
  return [`main.ts: copied ${name} (${facts}), but the gate refuses it:`, ...bad.map((l) => `  ${l}`)];
}

/** Width and height from a PNG IHDR or a JPEG frame header, else null. */
function imageDims(b: Uint8Array): { w: number; h: number } | null {
  const u16 = (at: number): number => (b[at]! << 8) | b[at + 1]!;
  const u32 = (at: number): number => ((b[at]! << 24) | (b[at + 1]! << 16) | (b[at + 2]! << 8) | b[at + 3]!) >>> 0;
  const pngSig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length >= 24 && pngSig.every((v, i) => b[i] === v) && String.fromCharCode(...b.subarray(12, 16)) === 'IHDR') {
    return { w: u32(16), h: u32(20) };
  }
  if (b.length < 3 || b[0] !== 0xff || b[1] !== 0xd8 || b[2] !== 0xff) return null;
  let at = 2;
  while (at + 9 <= b.length && b[at] === 0xff) {
    const m = b[at + 1]!;
    if (m === 0xff) at += 1;
    else if (m === 0x01 || (m >= 0xd0 && m <= 0xd8)) at += 2;
    else if (m >= 0xc0 && m <= 0xcf && m !== 0xc4 && m !== 0xc8 && m !== 0xcc) return { w: u16(at + 7), h: u16(at + 5) };
    else if (m === 0xd9 || m === 0xda) return null;
    else at += 2 + u16(at + 2);
  }
  return null;
}
