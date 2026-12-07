# Removing a Properties row needs no CSS: `.props` is a uniform-gap grid with no position-dependent rule

project fact

styles.css:4355 `.props` is `display: grid; grid-template-columns: 88px minmax(0,1fr); gap: var(--s2) var(--s3)`, `.props dd { margin: 0 }`, and nothing keys on row position (no `dt + dd`, no `:nth-child`). So deleting a whole `<dt>/<dd>` pair from Properties (as the Repository row was) needs no CSS change and cannot lose another row's spacing; the rows below shift up by one row + gap, which is the intent. Say that in the review instead of leaving the "nothing else moves" item to a browser-less person.
