Revert: slide 11 picture and fit-to-box images (v315)
Nothing here is published yet. To undo before publishing: git checkout -- . && git clean -fd content/lessons/images
To undo after publishing: git revert the commit, or copy backup/css/styles.css back over css/styles.css
(removes the v315 block) and restore the body files with git checkout <previous commit> -- content/lessons.
