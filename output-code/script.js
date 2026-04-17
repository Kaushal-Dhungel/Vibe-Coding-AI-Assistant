const displayContainer = document.querySelector('.calculator__display');
const previousOperandElement = document.getElementById('previous-operand');
const currentOperandElement = document.getElementById('current-operand');
const buttons = document.querySelectorAll('.calculator__button');

let currentOperand = '0';
let previousOperand = '';
let operation = null;
let shouldResetDisplay = false;
let errorState = false;

function formatNumber(value) {
  if (value === '' || value === null || value === undefined) return '';

  const stringValue = String(value);
  if (stringValue === 'Error') return stringValue;

  const numericValue = Number(stringValue);
  if (!Number.isFinite(numericValue)) return stringValue;

  return new Intl.NumberFormat('en-US', {
    maximumFractionDigits: 12,
  }).format(numericValue);
}

function setErrorState(message = 'Error') {
  errorState = true;
  shouldResetDisplay = true;
  currentOperand = message;
  previousOperand = '';
  operation = null;
  updateDisplay();
}

function clearErrorState() {
  errorState = false;
  displayContainer.classList.remove('display--error');
}

function updateDisplay() {
  if (errorState) {
    displayContainer.classList.add('display--error');
    previousOperandElement.textContent = '';
    currentOperandElement.textContent = currentOperand || 'Error';
    return;
  }

  clearErrorState();

  const currentText = currentOperand === '' ? '0' : formatNumber(currentOperand);
  const previousText = previousOperand && operation ? `${formatNumber(previousOperand)} ${operation}` : previousOperand ? formatNumber(previousOperand) : '';

  previousOperandElement.textContent = previousText;
  currentOperandElement.textContent = currentText;
}

function appendNumber(number) {
  if (errorState) clearAll();

  if (shouldResetDisplay) {
    currentOperand = number === '.' ? '0.' : String(number);
    shouldResetDisplay = false;
    updateDisplay();
    return;
  }

  if (number === '.' && currentOperand.includes('.')) return;
  if (currentOperand === '0' && number !== '.') {
    currentOperand = String(number);
  } else {
    currentOperand += String(number);
  }

  updateDisplay();
}

function compute() {
  if (errorState || !operation || previousOperand === '' || currentOperand === '') return;

  const prev = parseFloat(previousOperand);
  const curr = parseFloat(currentOperand);
  let result;

  switch (operation) {
    case '+':
      result = prev + curr;
      break;
    case '-':
      result = prev - curr;
      break;
    case '*':
      result = prev * curr;
      break;
    case '/':
      if (curr === 0) {
        setErrorState('Division by zero');
        return;
      }
      result = prev / curr;
      break;
    default:
      return;
  }

  currentOperand = String(result);
  previousOperand = '';
  operation = null;
  shouldResetDisplay = true;
  updateDisplay();
}

function chooseOperation(selectedOperation) {
  if (errorState) clearAll();

  if (currentOperand === '' && previousOperand === '') return;

  if (previousOperand !== '' && currentOperand !== '' && operation) {
    compute();
    previousOperand = currentOperand;
  } else if (currentOperand !== '') {
    previousOperand = currentOperand;
  }

  operation = selectedOperation;
  shouldResetDisplay = true;
  updateDisplay();
}

function clearAll() {
  currentOperand = '0';
  previousOperand = '';
  operation = null;
  shouldResetDisplay = false;
  errorState = false;
  updateDisplay();
}

function clearEntry() {
  if (errorState) {
    clearAll();
    return;
  }

  currentOperand = '0';
  shouldResetDisplay = false;
  updateDisplay();
}

function deleteLastDigit() {
  if (errorState) {
    clearAll();
    return;
  }

  if (shouldResetDisplay) {
    currentOperand = '0';
    shouldResetDisplay = false;
    updateDisplay();
    return;
  }

  if (currentOperand.length <= 1 || currentOperand === '0') {
    currentOperand = '0';
  } else {
    currentOperand = currentOperand.slice(0, -1);
  }

  updateDisplay();
}

function handleKeyboardInput(event) {
  const { key } = event;

  if (/^[0-9]$/.test(key)) {
    appendNumber(key);
    return;
  }

  if (key === '.') {
    appendNumber('.');
    return;
  }

  if (key === 'Enter' || key === '=') {
    event.preventDefault();
    compute();
    return;
  }

  if (key === 'Backspace') {
    event.preventDefault();
    deleteLastDigit();
    return;
  }

  if (key === 'Escape') {
    clearAll();
    return;
  }

  if (key === 'Delete') {
    clearEntry();
    return;
  }

  if (key === '+' || key === '-' || key === '*' || key === '/') {
    chooseOperation(key);
  }
}

buttons.forEach((button) => {
  button.addEventListener('click', () => {
    const action = button.dataset.action;
    const operand = button.dataset.operand;

    if (operand !== undefined && !action) {
      appendNumber(operand);
      return;
    }

    switch (action) {
      case 'all-clear':
        clearAll();
        break;
      case 'clear-entry':
        clearEntry();
        break;
      case 'delete-last-digit':
        deleteLastDigit();
        break;
      case 'equals':
        compute();
        break;
      case 'add':
        chooseOperation('+');
        break;
      case 'subtract':
        chooseOperation('-');
        break;
      case 'multiply':
        chooseOperation('*');
        break;
      case 'divide':
        chooseOperation('/');
        break;
      default:
        if (operand !== undefined) appendNumber(operand);
        break;
    }
  });
});

document.addEventListener('keydown', handleKeyboardInput);
updateDisplay();
