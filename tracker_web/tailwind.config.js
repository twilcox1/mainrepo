/** @type {import('tailwindcss').Config} */
module.exports = {
	content: ["./static/**/*.js", "./templates/**/*.html"],
	theme: {
		extend: {},
	},
	plugins: [
		require("tailwindcss-motion"),
		require("@tailwindcss/forms"),
		require("@tailwindcss/typography"),
		require("@tailwindcss/container-queries"),
		require("tailwindcss-animate"),
		require("tailwindcss-intersect")
	],
};
