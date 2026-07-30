function hitungTotal() {
    const paket = document.getElementById("paketSelect").value;
    const instalasi = 150000;

    if (paket === "") {
        alert("Silakan pilih paket terlebih dahulu!");
        return;
    }

    const total = parseInt(paket) + instalasi;
    document.getElementById("totalBiaya").innerText =
        "Total Biaya: Rp " + total.toLocaleString("id-ID");
}

document.getElementById("orderForm").addEventListener("submit", function(e) {
    e.preventDefault();

    const nama = document.getElementById("nama").value;
    const alamat = document.getElementById("alamat").value;
    const paketText = document.getElementById("paketSelect").options[
        document.getElementById("paketSelect").selectedIndex
    ].text;

    if (nama === "" || alamat === "") {
        alert("Mohon lengkapi data diri dan alamat pemasangan!");
    } else {
        alert("Terima kasih, " + nama +
              ". Pesanan layanan " + paketText +
              " Anda sedang kami proses.");
        document.getElementById("orderForm").reset();
        document.getElementById("totalBiaya").innerText = "";
    }
});
