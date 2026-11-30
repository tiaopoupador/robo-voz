// Prova da lista viva (30/11/2026, premium.md 6): cada ficha acende na palavra dela e o mouse dá o ✓.
// Pior caso: 4 fichas com rótulo comprido. Uso: npx remotion render src/index.ts ProvaLista out/prova-lista.mp4
import React from "react";
import { Icones } from "./kit2";
export const FIM_PROVA_LISTA = 9;
export const ProvaLista: React.FC = () => (
  <Icones titulo="A pesquisa de graça" itens={[
    { e: "🛍️", r: "o que você compra", em: 0.9, ck: 1.9 },
    { e: "📅", r: "quando compra", em: 2.4, ck: 3.3 },
    { e: "⏳", r: "de quanto em quanto tempo acaba a caixa", em: 3.9, ck: 5.2 },
    { e: "🧺", r: "junto com o quê", em: 5.8, ck: 7.3 },
  ]} />
);
