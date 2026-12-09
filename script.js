function randomChoice(arr) {
    return arr[Math.floor(Math.random() * arr.length)];
}

function generateName() {
    const firstNames = ["Скайрес", "Ланая", "Ларго", "Юрнеро", "Баланар", "Сплии", "Спун", "Сквии"];
    const lastNames = ["Дикий", "Теневой", "Штормовой", "Светлый", "Птица", "Огненный", "Лесной", "Храбрый"];
    return `${randomChoice(firstNames)} ${randomChoice(lastNames)}`;
}

function rollDice(sides = 6) {
    return Math.floor(Math.random() * sides) + 1;
}

function assignStats() {
    const statNames = ["Сила", "Ловкость", "Интеллект", "Мудрость", "Харизма"];
    const stats = {};
    for (const stat of statNames) {
        stats[stat] = rollDice(6) + rollDice(6) + rollDice(6);
    }
    return stats;
}

function generateRace() {
    const races = ["Человек", "Эльф", "Дварф", "Полурослик", "Тифлинг", "Драконорожденный", "Гном", "Полуорк"];
    return randomChoice(races);
}

function generateClass() {
    const classes = ["Воин", "Маг", "Плут", "Жрец", "Следопыт", "Паладин", "Бард", "Варвар"];
    return randomChoice(classes);
}

function calculateModifier(statValue) {
    return Math.floor((statValue - 10) / 2);
}

function generateBackstory() {
    const beginnings = [
        "Вырос в глухом лесу среди отшельников и",
        "Сбежал из богатой дворянской семьи и",
        "Потерял память после пьянки и",
        "Всю жизнь провел дома и",
        "Был обычным деревенским, но однажды"
    ];
    const endings = [
        "отправился на поиски утраченного семейного артефакта.",
        "поклялся отомстить гильдии наемников.",
        "теперь странствует по миру в поисках легкой наживы.",
        "ищет способ снять древнее проклятие со своего рода.",
        "мечтает прославиться на весь континент."
    ];
    return `${randomChoice(beginnings)} ${randomChoice(endings)}`;
}

function formatCharacterCard(name, race, charClass, stats, backstory) {
    document.getElementById("char-name").textContent = name;
    document.getElementById("char-race").textContent = race;
    document.getElementById("char-class").textContent = charClass;
    document.getElementById("char-backstory").textContent = backstory;

    const statsContainer = document.getElementById("char-stats");
    statsContainer.innerHTML = "";

    for (const [stat, value] of Object.entries(stats)) {
        const mod = calculateModifier(value);
        const modStr = mod >= 0 ? `+${mod}` : `${mod}`;

        const item = document.createElement("div");
        item.className = "stat-item";
        item.innerHTML = `
            <span>${stat}</span>
            <span class="stat-value">${value} <span class="stat-mod">(${modStr})</span></span>
        `;
        statsContainer.appendChild(item);
    }

    document.getElementById("character-card").classList.remove("hidden");
}

function main() {
    const name = generateName();
    const race = generateRace();
    const charClass = generateClass();
    const stats = assignStats();
    const backstory = generateBackstory();
    formatCharacterCard(name, race, charClass, stats, backstory);
}

document.getElementById("generate-btn").addEventListener("click", main);
