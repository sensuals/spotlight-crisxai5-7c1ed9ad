// Entry program for the @crisxai5 spotlight bounty on make.fun.
// The entry itself is the X post; this program only hands its address to
// the grader. It reads POST.json from the repository root (or from
// MAKEFUN_BOT_DIR when the grader runs it locally) and writes the exact
// same bytes to POST.json inside the output directory
// (MAKEFUN_OUTPUT_DIR, default /output). No network, no clock, no files
// outside the repository, so repeated runs produce identical output.
import { copyFileSync, existsSync, mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const botDir = process.env.MAKEFUN_BOT_DIR ?? '/bot';
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

mkdirSync(outputDir, { recursive: true });
try {
  copyFileSync(join(botDir, 'POST.json'), join(outputDir, 'POST.json'));
  // Verify the copy is a readable post address before reporting success,
  // so a truncated or placeholder POST.json fails loudly instead of
  // silently handing the grader a bad entry.
  const copied = JSON.parse(readFileSync(join(outputDir, 'POST.json'), 'utf8'));
  if (typeof copied.url !== 'string' || !copied.url.startsWith('https://x.com/')) {
    console.error('POST.json does not name an X post address');
    process.exit(1);
  }
} catch (err) {
  if (err instanceof SyntaxError) {
    console.error('POST.json is not valid JSON');
  } else {
    console.error(`Could not copy POST.json from ${botDir}: ${(err).message}`);
  }
  process.exit(1);
}
