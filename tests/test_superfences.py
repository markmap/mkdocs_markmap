"""Regression test for issue #76.

pymdown-extensions 12.1 added a required ``reset`` argument to
``SuperFencesCodeExtension.extend_super_fences()``. Registering the markmap
fence with three arguments raised a TypeError, which was logged as
"unexpected error", and the markmap fence was left unrendered.
"""
import logging
import unittest

import markdown

from mkdocs_markmap.extension import MarkmapExtension


SOURCE = "# Hi\n\n```markmap\n# a\n## b\n```\n"


class _Capture(logging.Handler):
    def __init__(self):
        super().__init__()
        self.records = []

    def emit(self, record):
        self.records.append(record)


class SuperfencesTest(unittest.TestCase):
    def test_markmap_fence_renders_with_superfences(self):
        handler = _Capture()
        logger = logging.getLogger("mkdocs.markmap")
        logger.addHandler(handler)
        try:
            html = markdown.markdown(
                SOURCE,
                extensions=["pymdownx.superfences", MarkmapExtension()],
            )
        finally:
            logger.removeHandler(handler)

        errors = [r.getMessage() for r in handler.records if r.levelno >= logging.ERROR]
        self.assertEqual(errors, [])
        self.assertIn("language-markmap", html)
        self.assertNotIn("```markmap", html)


if __name__ == "__main__":
    unittest.main()
