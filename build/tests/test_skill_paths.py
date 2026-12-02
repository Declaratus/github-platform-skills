"""Every bundled path a SKILL.md names must exist, so an upstream move fails the refresh PR."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILLS = {p.parent.name: p.parent for p in sorted(ROOT.glob('plugins/*/skills/*/SKILL.md'))}

TOKEN = re.compile(r'`([^`\s]+(?:\.md|/))`')
SKILL_NAME = re.compile(r'`(github-[a-z-]+)`')
# Worked examples in the "map a link to a file" instructions, not real pages.
EXAMPLES = {'references/a/b.md', 'references/a/b/index.md',
            'references/how-tos/foo/bar.md', 'references/how-tos/foo/index.md'}
# URL paths, upstream repo paths, and paths in the user's repo or home dir.
NOT_BUNDLED = ('/', 'http', 'content/', 'src/', '.', '~')


def index(skill):
    return sorted(p.relative_to(skill).as_posix() for p in skill.rglob('*'))


def parent(path):
    return path.rpartition('/')[0]


def under(path, base):
    return not base or path.startswith(base + '/')


def resolve(token, paths, line_base, block_base, prev):
    """Return the bundled path a token names, '' when it is missing, None when it can't be placed."""
    if token.startswith('.../'):
        tail = token[4:]
        # ".../x" after a full path on the same line means x sits beside it, give or take one level.
        base = parent(parent(prev)) if prev else ''
        hits = [p for p in paths if p.endswith('/' + tail) and under(p, base)]
    elif '/' in token:
        anchored = [f'{b}/{token}' for b in (line_base, block_base) if b]
        hits = [p for p in anchored if p in paths] or [
            p for p in paths if p == token or p.endswith('/' + token)]
    else:
        # A bare name is only checkable inside a list that names its directory.
        base = line_base or block_base
        if not base:
            return None
        hits = [p for p in paths if p == f'{base}/{token}']
    return hits[0] if hits else ''


def check(skill, paths, siblings):
    """Yield (token, line number) for every bundled path that no longer resolves."""
    block_base = ''
    for number, line in enumerate((skill / 'SKILL.md').read_text(encoding='utf-8').splitlines(), 1):
        if not line.strip():
            block_base = ''
            continue
        line_base, prev = '', ''
        for raw in TOKEN.findall(line):
            token = raw.removeprefix('${CLAUDE_SKILL_DIR}/').removeprefix('./')
            local = token.startswith(NOT_BUNDLED) and not token.startswith('.../')
            if token in EXAMPLES or local or re.search(r'[<>{}$*]', token):
                continue
            token = token.rstrip('/')
            found = resolve(token, paths, line_base, block_base, prev)
            if found == '':
                # "Use the `github-copilot-docs` skill (its `references/...`)" points into a sibling.
                for name in SKILL_NAME.findall(line):
                    if name in siblings and resolve(token, siblings[name], '', '', prev):
                        found = None
                        break
                else:
                    yield token, number
                    continue
            if found:
                prev = found
                if raw.endswith('/'):
                    line_base = found
                    if line.rstrip().endswith(':'):
                        block_base = found


class SkillPathTests(unittest.TestCase):
    def test_skill_md_paths_exist(self):
        self.assertTrue(SKILLS)
        indexes = {name: index(skill) for name, skill in SKILLS.items()}
        for name, skill in SKILLS.items():
            siblings = {n: p for n, p in indexes.items() if n != name}
            for token, number in check(skill, indexes[name], siblings):
                with self.subTest(skill=name, line=number, path=token):
                    self.fail(f'SKILL.md line {number} names {token}, which is not bundled in {name}')


if __name__ == '__main__':
    unittest.main()
