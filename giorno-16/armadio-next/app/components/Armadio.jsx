"use client";
import { Button } from "@/components/ui/button";
import {
  Card,
  CardContent,
  CardDescription,
  CardFooter,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";
import { Label } from "@/components/ui/label";
import { Input } from "@base-ui/react";
import { useState } from "react";

export default function Armadio() {
  const [nome, setNome] = useState("");
  const [parola, setParola] = useState("");

  function reset() {
    setNome("");
    setParola("");
  }

  const controllo_campo = parola === "" && nome === "" ? true : false;
  return (
    <Card>
      <CardHeader>
        <CardTitle className="font-bold">L'armadio</CardTitle>
        <CardDescription>
          Dite il vostro nome e la parola d'ordine
        </CardDescription>
      </CardHeader>
      <CardContent>
        <Label htmlFor="nome" className="font-bold">
          Il tuo nome
        </Label>
        <Input
          id="nome"
          placeholder="Inserisci il nome"
          className="border-2 rounded-sm mt-2 mb-2 p-1"
          value={nome}
          onChange={(e) => setNome(e.target.value)}
        />
        <Label htmlFor="password" className="font-bold">
          La parola d'ordine
        </Label>
        <Input
          type="password"
          id="password"
          className="border-2 rounded-sm mt-2 p-1"
          value={parola}
          onChange={(e) => setParola(e.target.value)}
        />
      </CardContent>
      <CardFooter className="flex flex-col items-center">
        <Button className="w-full mb-2" disabled={controllo_campo}>
          Entra a Narnia
        </Button>
        <Button variant="outline" className="w-full" onClick={() => reset()}>
          Torna nella stanza
        </Button>
      </CardFooter>
      {nome && (
        <p className="text-center mb-2">Ti aspettano a Narnia, {nome}</p>
      )}
    </Card>
  );
}
