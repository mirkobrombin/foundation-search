# search

Full text search inside a Foundation program, with the best documents first.

- `New` starts an `Index`. `Add` puts a document in under a name, and a document that has the name already is
  replaced. `Remove` takes one out.
- `AddTexts` adds a document of several texts that count differently, such as a title and a body.
- `Search` returns the names of the documents that fit a query the best, with their scores.

A query has words, and every document with one of them is a hit. `"red wine"` finds words in a row, `win*` the start of
a word, `+wine` what must be there and `-white` what must not. Any text is a query, so nothing that a person types is a
mistake.

Words are compared without regard to case and accents, and an apostrophe parts them: `universita` finds
`L'Università`. Words are not brought to their stem, so for `wines` ask `wine*`. The order is that of BM25, with the
usual numbers 1.2 and 0.75.

The index is held in memory, and is made again when the program starts. 20000 documents of 100 words take about ten
seconds to add, and some milliseconds to search.

## Use

```
dependency search ^0.1.0 registry foundation
```

```foundation
import search

fn shelf() search.Index {
    var index = search.New()
    index.Add("chianti", "A red wine from the hills of Tuscany")
    index.Add("soave", "A white wine from Veneto")
    index
}

fn reds(index search.Index) usize {
    index.Search("+wine -white tusc*", 10).Len()
}
```

The tests add, replace and remove random documents, and compare more than 800 queries with `gen/main.py`, which goes
through every text word by word.

## License

MIT OR Apache-2.0.
