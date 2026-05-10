import axios from "axios";

const products = [
  { id: 1, name: "Phone", stock: 5 },
  { id: 2, name: "Laptop", stock: 0 },
];

function addToCart(id) {
  axios
    .post("http://localhost:8000/api/add-to-cart/", {
      product_id: id,
      quantity: 1,
    })
    .then((res) => alert(res.data.message))
    .catch((err) => alert(err.response.data.error));
}

export default function ProductList() {
  return (
    <>
      {products.map((p) => (
        <div key={p.id}>
          <h3>{p.name}</h3>
          <button
            disabled={p.stock === 0}
            onClick={() => addToCart(p.id)}
          >
            Add To Cart
          </button>
        </div>
      ))}
    </>
  );
}