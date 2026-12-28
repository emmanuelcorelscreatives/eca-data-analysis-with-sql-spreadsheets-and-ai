# Challenge: validate payment status and count exceptions

The current validation suite checks the subscription mart. It does not test payment status, and it does not record how many rows were set aside.

1. Add a test named accepted_payment_status.
2. Expected result: 0 rows in int_invoices_valid whose payment_status is not paid or failed.
3. Add a test named invoice_exceptions_recorded.
4. Expected result: 524, the orphan invoices plus the invoices with a missing amount.
5. Keep every existing test passing.
6. Write the updated suite to outputs/validation_results.txt.

The solution is in solution/.
