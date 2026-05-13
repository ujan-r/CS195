window.onload = main;

const cards = document.getElementsByClassName("card");
const selected = []

function shuffled(arr) {
	for (let i = arr.length - 1; i > 0; i--) {
		const j = Math.floor(Math.random() * (i + 1));
		[arr[i], arr[j]] = [arr[j], arr[i]];
	}
	return arr;
}

const order = shuffled([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]);
const groups = [
	[order.indexOf(0), order.indexOf(1), order.indexOf(2), order.indexOf(3)].toSorted(),
	[order.indexOf(4), order.indexOf(5), order.indexOf(6), order.indexOf(7)].toSorted(),
	[order.indexOf(8), order.indexOf(9), order.indexOf(10), order.indexOf(11)].toSorted(),
	[order.indexOf(12), order.indexOf(13), order.indexOf(14), order.indexOf(15)].toSorted(),
];

async function main() {
	console.log(order);
	console.log(groups);
	input = await fetch("words.txt");
	text = await input.text();
	console.log(text);
	const words = text.split("\n");

	for (let i = 0; i < cards.length; i++) {
		cards[i].onclick = () => handleClick(i);
		p = document.createElement("p");
		p.textContent = words[order[i]];
		cards[i].appendChild(p);
	}
}

function handleClick(id) {
	if (selected.includes(id)) {
		selected.pop(id);
		cards[id].classList.remove("selected");
	} else {
		selected.push(id);
		cards[id].classList.add("selected");
	}

	if (selected.length === 4) {
		handleAttempt();
	}
}

function handleAttempt() {
	for (let i = 0; i < groups.length; i++) {
		if (selected.toSorted().toString() == groups[i].toString()) {
			for (let id of selected) {
				cards[id].setAttribute("data-group", i);
				cards[id].onclick = undefined;
			}
			break;
		}
	}

	for (let id of selected) {
		cards[id].classList.remove("selected");
	}
	selected.length = 0;
}
