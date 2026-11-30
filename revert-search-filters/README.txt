To go back to the search before the filters were added (v88, before the filters):
  1. Copy revert-search-filters/search.js over js/search.js
  2. Copy revert-search-filters/main.js over js/main.js
  3. Copy revert-search-filters/styles.css over css/styles.css  
NOTE: styles.css here is the version from before the filter styles were added, so it still has the Previous/Next, print and report-link styles. The generator and search index can stay as they are: the extra "difficulty" fields in the search index are ignored by the old search.js.
Then run your normal build.
