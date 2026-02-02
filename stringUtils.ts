/**
 * Return the reversed copy of the given string.
 *
 * Keep this implementation simple and predictable.
 */
export function reverseString(s: string): string {
  return s.split('').reverse().join('');
}

// small default export for convenience
export default reverseString;
