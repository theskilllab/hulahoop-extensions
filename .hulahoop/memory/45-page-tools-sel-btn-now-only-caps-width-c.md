# `.page-tools .sel-btn` now only caps width; corners come from the base `.sel-btn` rule

project fact

After this task, `styles.css` has one `.page-tools .sel-btn { max-width: 220px }` after `.pill`, no cost-scoped rule, and `Select.test.tsx` pins exactly one such rule with no radius plus no `.cost-control .page-tools .sel-btn`.
