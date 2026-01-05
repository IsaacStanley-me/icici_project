// Initialize current currency from data attributes
const currencyData = JSON.parse(document.getElementById('currency-data').textContent);
let currentCurrency = {
    code: currencyData.code,
    flag: currencyData.flag,
    name: currencyData.name,
    rate: 1
};

let withdrawAmount = 0;

// Show currency converter when amount is entered
document.querySelector('input[name="amount"]')?.addEventListener('input', function() {
    const amount = parseFloat(this.value) || 0;
    withdrawAmount = amount;
    
    if (amount > 0) {
        document.getElementById('currencyConverter').style.display = 'block';
        updateConvertedAmount();
    } else {
        document.getElementById('currencyConverter').style.display = 'none';
    }
    
    checkBalance();
});

// Toggle currency dropdown
window.toggleCurrencyDropdown = function() {
    const options = document.getElementById('currencyOptions');
    if (options) {
        options.style.display = options.style.display === 'none' ? 'block' : 'none';
    }
};

// Select currency
window.selectCurrency = function(code, flag, name, rate) {
    currentCurrency = { code, flag, name, rate };
    const selectedCurrency = document.getElementById('selectedCurrency');
    if (selectedCurrency) {
        selectedCurrency.textContent = `${code} - ${name}`;
    }
    updateConvertedAmount();
    
    const options = document.getElementById('currencyOptions');
    if (options) {
        options.style.display = 'none';
    }
};

// Update converted amount
function updateConvertedAmount() {
    if (withdrawAmount > 0) {
        const converted = withdrawAmount * currentCurrency.rate;
        const formatted = new Intl.NumberFormat('en-US', {
            style: 'currency',
            currency: currentCurrency.code
        }).format(converted);
        const convertedElement = document.getElementById('convertedAmount');
        if (convertedElement) {
            convertedElement.textContent = formatted;
        }
    }
}

// Get balance from data attribute
const userBalance = parseFloat(document.getElementById('balance-data')?.dataset.balance || '0');

// Check balance
function checkBalance() {
    const notice = document.getElementById('insufficientNotice');
    const withdrawBtn = document.getElementById('withdrawBtn');
    
    if (!notice || !withdrawBtn) return;
    
    if (withdrawAmount > userBalance) {
        notice.style.display = 'block';
        withdrawBtn.disabled = true;
        const balanceAmount = notice.querySelector('.balance-amount');
        if (balanceAmount) {
            balanceAmount.textContent = currentCurrency.flag + ' ' + userBalance.toFixed(2);
        }
    } else {
        notice.style.display = 'none';
        withdrawBtn.disabled = false;
    }
}

// Close dropdown when clicking outside
document.addEventListener('click', function(event) {
    if (!event.target.closest('.currency-dropdown')) {
        const options = document.getElementById('currencyOptions');
        if (options) {
            options.style.display = 'none';
        }
    }
});
