const tesori = [
  { id: 1, nome: "Lampada a olio", valore: 3, maledetto: false },
  { id: 2, nome: "Tappeto volante", valore: 800, maledetto: false },
  { id: 3, nome: "Rubino della scimmia", valore: 1200, maledetto: true },
  { id: 4, nome: "Scarabeo d'oro", valore: 450, maledetto: false },
  { id: 5, nome: "Clessidra rossa", valore: 600, maledetto: true },
  { id: 6, nome: "Flauto del mercante", valore: 40, maledetto: false },
];

const lista = document.querySelector(".tesori");
const conta = document.querySelector("#conta");

function disegna(elenco) {
  lista.replaceChildren();
  for (const tesoro of elenco) {
    const scheda = document.createElement("article");
    scheda.classList.add("card");
    if (tesoro.maledetto) scheda.classList.add("maledetto");
    const nome = document.createElement("h3");
    nome.textContent = tesoro.nome;
    const valore = document.createElement("p");
    valore.textContent = `${tesoro.valore} monete`;
    scheda.append(nome, valore);
    lista.append(scheda);
  }
  conta.textContent = `${elenco.length} tesori in vetrina`;
}

disegna(tesori);
