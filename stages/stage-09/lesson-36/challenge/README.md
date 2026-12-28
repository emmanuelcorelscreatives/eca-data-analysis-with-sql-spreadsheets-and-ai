# Lesson 36 challenge: review the West / Web slice

Set the Region filter to West and the Channel filter to Web.
Confirm the filtered order count and filtered net revenue against SQL, and confirm the control tie says FILTERED VIEW while the control rows stay 225.

```bash
python3 scripts/apply_filters.py West Web
python3 scripts/show_dashboard.py values
```
