function totalPrices(prices) {
    let total = 0;

    for (const price of prices) {
        const numericPrice = Number(price);
        if (!Number.isFinite(numericPrice)) {
            throw new TypeError("Each price must be numeric");
        }
        total += numericPrice;
    }

    return total;
}

const cart = ["12.50", "4.25", "8.00"];
const subtotal = totalPrices(cart);
const taxRate = 0.08;
const tax = subtotal * taxRate;

console.log("Subtotal:", subtotal);
console.log("Tax:", tax);
console.log("Total:", subtotal + tax);
