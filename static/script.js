// Basic JavaScript form validation
function validateForm() {
    const amount = document.getElementById('amount').value;
    if (amount <= 0) {
        alert("Please enter a valid amount greater than zero.");
        return false; // Prevents form submission
    }
    return true;
}