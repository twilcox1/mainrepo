export function createProductSearch() {
	const bigDiv = document.getElementById("bigdiv");
	if (!bigDiv) return;
	const productElements = document.createElement("div");
	productElements.id = "productelements";
	productElements.classList.add(
		"items-stretch",
		"relative",
		"animate-in",
		"fade-in",
		"slide-in-from-bottom-48",
		"duration-1000"
	);
	const productSearch = document.createElement("input");
	productSearch.id = "productsearch";
	productSearch.placeholder = "Enter product name";
	productSearch.required = true;
	productSearch.type = "text";
	productSearch.classList.add(
		"p-2",
		"text-sm",
		"border",
		"border-gray-300",
		"rounded-md",
		"h-10",
		"bg-gray-50"
	);
	const productButton = document.createElement("button");
	productButton.id = "productbutton";
	productButton.type = "button";
	productButton.textContent = "Search";
	productButton.classList.add(
		"h-10",
		"bg-blue-500",
		"text-white",
		"rounded",
		"hover:bg-blue-900",
		"p-1",
		"text-sm",
		"shadow-md",
		"mt-1"
	);
	productButton.addEventListener("click", () => {
		createProductResults();
	});
	productElements.appendChild(productSearch);
	productElements.appendChild(document.createTextNode(" "));
	productElements.appendChild(productButton);

	setTimeout(() => {
		bigDiv.appendChild(productElements);
	}, 1000);
}

export function createProductResults() {
	const productElements = document.getElementById("productelements");
	let resultsContainer = document.getElementById("resultscontainer");

	if (!resultsContainer) {
		resultsContainer = document.createElement("div");
		resultsContainer.id = "resultscontainer";
		resultsContainer.classList.add(
			"animate-in",
			"fade-in",
			"slide-in-from-bottom-48",
			"duration-500",
			"grid",
			"grid-col-3",
			"bg-gray-300",
			"rounded",
			"p-1",
			"mt-0.5"
		);
		productElements.appendChild(resultsContainer);
	}
	const card = document.createElement("div");
	card.id = "cardtest";
	card.classList.add(
		"animate-in",
		"fade-in",
		"duration-200",
		"grid",
		"grid-cols-3",
		"bg-white",
		"p-2",
		"w-[358px]",
		"h-[196px]",
		"hover:motion-preset-seesaw",
		"m-10"
	);
	const image = document.createElement("img");
	image.src =
		"https://www.kroger.com/product/images/medium/front/0001111050277";
	image.alt = "milk";
	image.classList.add(
		"rounded-md",
		"mt-1",
		"mb-1",
		"w-full",
		"h-full",
		"object-contain"
	);
	const title = document.createElement("h3");
	title.id = "title";
	title.textContent = "Juicy Mommy Milkers";
	title.classList.add(
		"text-xl",
		"font-bold",
		"mb-2",
		"col-span-2",
		"text-center"
	);
	const productDescription = document.createElement("p");
	productDescription.id = "description";
	productDescription.classList.add(
		"text-m",
		"mb-2",
		"col-span-2",
		"text-center"
	);
	productDescription.textContent = "soft kitty";
	const textContainer = document.createElement("div");
	textContainer.classList.add(
		"col-span-2",
		"flex",
		"flex-col",
		"justify-center",
		"p-4"
	);

	textContainer.appendChild(title);
	textContainer.appendChild(productDescription);
	card.appendChild(textContainer);
	card.appendChild(image);
	resultsContainer.appendChild(card);
	productElements.appendChild(resultsContainer);
}
