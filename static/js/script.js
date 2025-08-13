const dropdown = document.querySelector('.navDropDown');
const icon = document.querySelector('.dropdown-icon');

icon.addEventListener('click', () => {
    dropdown.classList.toggle('show');
});
