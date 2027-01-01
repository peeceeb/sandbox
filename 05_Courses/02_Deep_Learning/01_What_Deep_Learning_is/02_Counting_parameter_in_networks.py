def dense_params(n_in, n_out):
    # one weight per input for each neuron, plus one bias per neuron
    return n_in * n_out + n_out

networks = {
    "3-5-4-3 (the board's multi-layer network)": [3, 5, 4, 3],
    "784-512-512-10 (an image classifier)": [784, 512, 512, 10],
}
for name, sizes in networks.items():
    total = sum(dense_params(a, b) for a, b in zip(sizes, sizes[1:]))
    print(f"{name}: {total:,} parameters")

updates = 669_706 * (60_000 // 32) * 10   # parameters x batches of 32 x 10 epochs
print(f"weight updates over 10 epochs of 60,000 images: {updates:,}")