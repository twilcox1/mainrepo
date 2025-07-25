import { createProductSearch } from "./untils.js";
document.addEventListener("DOMContentLoaded", () => {
	const zipinput = document.getElementById("zipcode_input");
	const productinput = document.getElementById("product_entry");
	const zipbutton = document.getElementById("zip_button");
	const zipelements = document.getElementById("zipelements");

	zipinput.addEventListener("input", () => {
		if (zipinput.checkValidity()) {
			zipinput.classList.remove("ring-red-500", "ring-2");
			zipinput.classList.add("ring-1", "ring-green-500");
		} else {
			zipinput.classList.add("ring-2", "ring-red-500");
			productinput.classList.add("hidden");
		}
	});
	const zipresults = document.createElement("div");
	zipresults.id = "zipresults";
	zipresults.classList.add(
		"absolute",
		"animate-in",
		"fade-in",
		"slide-in-from-bottom-48",
		"bg-gray-100",
		"border",
		"shadow-md",
		"rounded",
		"flex-col",
		"p-2",
		"item-stretch",
		"justify-center",
		"font-poppins",
		"ease-in-out",
		"duration-1000",
		"w-full",
		"items-stretch",
		"scale-in"
	);

	zipbutton.addEventListener("click", () => {
		if (zipinput.checkValidity()) {
			fetch("/location", {
				method: "POST",
				headers: {
					"Content-Type": "application/json",
				},
				body: JSON.stringify(zipinput.value),
			})
				.then((res) => res.json())
				.then((data) => {
					for (const two of data) {
						console.log(two);
						for (const [addr, strnm] of Object.entries(two)) {
							console.log(addr);
							console.log(strnm);
							const li = document.createElement("button");
							li.id = strnm;
							li.textContent = addr;
							li.dataset.role = "zippie";
							li.setAttribute("type", "button");
							li.classList.add(
								"m-1",
								"font-pippins",
								"font-bold",
								"text-sm",
								"p-2",
								"shadow-md",
								"animate-in",
								"fade-in",
								"w-full",
								"h-full",
								"hover:scale-105",
								"active:scale-95"
							);

							li.addEventListener("click", () => {
								console.log(strnm);
								console.log(addr);
								fetch("/save-store", {
									method: "POST",
									headers: {
										"Content-Type": "application/json",
									},

									body: JSON.stringify({ strnm: addr }),
								});
								zipresults.classList.remove(
									"animate-in",
									"slide-in-from-bottom-48",
									"scale-in",
									"fade-in"
								);
								zipresults.classList.add("animate-out", "fade-out", "collapse");
								zipinput.classList.add(
									"animate-out",
									"fade-out",
									"collapse",
									"duration-1000"
								);
								document
									.querySelectorAll('[data-role="zippie"]')
									.forEach((el) => {
										el.classList.remove("fade-in", "animate-in"),
											el.classList.add(
												"animate-out",
												"fade-out",
												"collapse",
												"duration-1000"
											);
									});
								setTimeout(() => {
									zipresults.remove();
									zipelements.remove();
									createProductSearch();
								}, 500);
							});
							zipresults.appendChild(li);
						}
					}
					zipelements.appendChild(zipresults);
				});
		}
	});
});
