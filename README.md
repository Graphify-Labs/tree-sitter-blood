# tree-sitter-blood

A [tree-sitter](https://tree-sitter.github.io/) grammar for the
[Blood](https://github.com/anomalyco/blood) language, with Python bindings.

Forked from Anomaly's `editors/tree-sitter` grammar (MIT). See NOTICE.

```python
import tree_sitter_blood
from tree_sitter import Language, Parser
parser = Parser(Language(tree_sitter_blood.language()))
tree = parser.parse(open("foo.blood", "rb").read())
```
