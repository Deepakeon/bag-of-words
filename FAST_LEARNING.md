# Fast-Learning Template: Bag of Words

## 1. Scope & Just-in-Time Filter
* **Target slice:** Pure-Python BoW vectorizer (`fit` + `transform`) in `bag_of_words.py`.
* **Need to know:** Lowercase + regex/split tokenization, `word -> index` vocab dict, count vectors (`list[int]`).
* **Should know:** Punctuation stripping, ignoring out-of-vocabulary (OOV) words in `transform`, `fit_transform`.
* **Defer (nice to know):** Stop-words, n-grams, TF-IDF, sparse matrices (`numpy`/`scipy`).
* **Beginner traps:**
  * Adding OOV words to vocab during `transform` (must ignore them).
  * Unstable vocab ordering (sort unique tokens before indexing).

## 2. Worked Example
Docs: `["the cat sat", "the dog sat"]`
1. **Tokenize:** `[["the", "cat", "sat"], ["the", "dog", "sat"]]`
2. **Vocab (`fit`, sorted):** `{"cat": 0, "dog": 1, "sat": 2, "the": 3}`
3. **Vectors (`transform`):**
   * `"the cat sat"` -> `[1, 0, 1, 1]`
   * `"the dog sat"` -> `[0, 1, 1, 1]`
   * OOV `"the bird"` -> `[0, 0, 0, 1]` (`"bird"` skipped)

## 3. Sandbox Task (30m block, ship ugly first)
Implement in `bag_of_words.py` and run with `./venv/bin/python bag_of_words.py`:
- [ ] `tokenize(text: str) -> list[str]` (lowercase, strip punctuation)
- [ ] `BagOfWords` class with `fit(docs)` and `transform(docs) -> list[list[int]]`
- [ ] Add 3 `assert`s: normal docs, OOV word, punctuation/case (`"Cat, cat!"`)

## 4. Retrieval & Feedback Loop
- [ ] Diagnose errors from memory (explain *why* + predict fix) before searching/asking AI.
- [ ] Verify against test output immediately.

## 5. Spaced Drill
* **Bottleneck / bug log:** _(record what broke and why)_
* **Next drill:** Extend to bigrams (`ngram_range=(1, 2)`) or TF-IDF.
