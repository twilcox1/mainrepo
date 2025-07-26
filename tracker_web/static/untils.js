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
		"bg-gray-50",
		"font-poppins"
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
		"mt-1",
		"font-poppins"
	);
	productElements.appendChild(productSearch);
	productElements.appendChild(document.createTextNode(" "));
	productElements.appendChild(productButton);

	setTimeout(() => {
		bigDiv.appendChild(productElements);
	}, 1000);
	productButton.addEventListener("click", () => {
		const searchvalue = document.getElementById("productsearch").value;
		fetch("/productlist", {
			method: "POST",
			headers: {
				"Content-Type": "application/json",
			},
			body: JSON.stringify(searchvalue),
		})
			.then((res) => res.json())
			.then((productlist) => {
				createProductResults(productlist);
			});
	});
}

export function createProductResults(productlist) {
	console.log(productlist);
	const productElements = document.getElementById("productelements");
	let resultsContainer = document.getElementById("resultscontainer");
	console.log("found resultsContainer?", resultsContainer);

	if (!resultsContainer) {
		resultsContainer = document.createElement("div");
		resultsContainer.id = "resultscontainer";
		resultsContainer.classList.add(
			"opacity-0",
			"translate-y-4",
			"transition-all"
		);
		productElements.appendChild(resultsContainer);
		void resultsContainer.offsetHeight;
		requestAnimationFrame(() => {
			resultsContainer.classList.remove("opacity-0", "translate-y-4");
			resultsContainer.classList.add(
				"animate-in",
				"fade-in",
				"slide-in-from-bottom-48",
				"duration-500",
				"grid",
				"grid-cols-3",
				"bg-gray-300",
				"rounded",
				"p-1",
				"mt-0.5",
				"font-poppins",
				"grid-rows-4",
				"min-h-[1082px]",
				"min-w-[792px]",
				"overflow-hidden"
			);
		});
	}
	resultsContainer.addEventListener("animationend", () => {
		resultsContainer.classList.remove(
			"animate-in",
			"fade-in",
			"slide-in-from-bottom-48"
		);
	});
	// setTimeout(() => {
	// 	let index = 0;
	// 	for (const product of productlist) {
	// 		const id = product.productid;
	// 		const desc = product.productdesc;
	// 		const card = document.createElement("div");
	// 		card.id = "cardtest";
	// 		card.classList.add("opacity-0", "translate-y-4", "transition-all");
	// 		index++;
	// 		card.dataset.productId = id;
	// 		const image = document.createElement("img");
	// 		image.src = `https://www.kroger.com/product/images/medium/front/${id}`;
	// 		image.alt = desc;
	// 		image.classList.add(
	// 			"rounded-md",
	// 			"m-auto",
	// 			"w-full",
	// 			"h-full",
	// 			"object-contain"
	// 		);
	// 		// const title = document.createElement("h3");
	// 		// title.id = "title";
	// 		// title.textContent = "Juicy Mommy Milkers";
	// 		// title.classList.add(
	// 		// 	"text-l",
	// 		// 	"font-bold",
	// 		// 	"col-span-2",
	// 		// 	"text-center",
	// 		// 	"m-auto",
	// 		// 	"h-[80px]"
	// 		// );
	// 		const productDescription = document.createElement("p");
	// 		productDescription.id = "description";
	// 		productDescription.classList.add(
	// 			"text-m",
	// 			"mb-2",
	// 			"col-span-2",
	// 			"text-center",
	// 			"m-auto"
	// 		);
	// 		productDescription.textContent = desc;
	// 		const textContainer = document.createElement("div");
	// 		textContainer.classList.add(
	// 			"col-span-2",
	// 			"flex",
	// 			"flex-col",
	// 			"justify-center",
	// 			"font-poppins",
	// 			"m-auto"
	// 		);

	// 		textContainer.appendChild(productDescription);
	// 		card.appendChild(textContainer);
	// 		card.appendChild(image);

	// 		resultsContainer.appendChild(card);
	// 		requestAnimationFrame(() => {
	// 			card.classList.remove("opacity-0", "translate-y-4");
	// 			card.classList.add(
	// 				"animate-in",
	// 				"fade-in",
	// 				"duration-200",
	// 				"grid",
	// 				"grid-cols-3",
	// 				"bg-white",
	// 				"p-2",
	// 				"w-[358px]",
	// 				"h-[196px]",
	// 				"scale-95",
	// 				"hover:scale-105",
	// 				"m-10",
	// 				"rounded",
	// 				"m-auto",
	// 				"hover:shadow",
	// 				"duration-100",
	// 				`delay-[${index * 100}ms]`
	// 			);
	// 		});
	// 	}
	// }, 500);
}
