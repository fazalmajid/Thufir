const LIST_RE = /^(\s*)([-*+]|\d+[.)])(\s+)(\[[ xX]\]\s+)?/;

export interface ListContinuation {
	// Text to insert at the caret, or null when the empty item should be removed instead.
	insert: string | null;
	// Start offset of the current line, used when removing an empty item.
	lineStart: number;
}

// Returns how Enter should behave at `caret` in `value`, or null for default behaviour.
export function continueList(value: string, caret: number): ListContinuation | null {
	const lineStart = value.lastIndexOf('\n', caret - 1) + 1;
	const line = value.slice(lineStart, caret);
	const m = LIST_RE.exec(line);
	if (!m) return null;
	const [prefix, indent, marker, space, checkbox] = m;
	if (line.slice(prefix.length).trim() === '' && value.slice(caret).split('\n', 1)[0].trim() === '') {
		return { insert: null, lineStart };
	}
	if (caret < lineStart + prefix.length) return null;
	const next = /^\d/.test(marker) ? `${parseInt(marker, 10) + 1}${marker.slice(-1)}` : marker;
	return { insert: `\n${indent}${next}${space}${checkbox ? '[ ] ' : ''}`, lineStart };
}
