"use client";

import { useState } from "react";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Button } from "@/components/ui/button";
import {
  Card,
  CardAction,
  CardContent,
  CardDescription,
  CardFooter,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";

export default function Armadio() {
  const [nome, setNome] = useState("");
  const [parola, setParola] = useState("");
  const isDisabled = parola == "" || nome == "";
  function svuota() {
    setNome("");
    setParola("");
  }
  return (
    <Card className="max-w-sm w-full">
      <CardHeader>
        <CardTitle> L'armadio</CardTitle>
        <CardDescription>
          Dite il vostro nome e la parola d'ordine
        </CardDescription>
      </CardHeader>
      <CardContent>
        <Label htmlFor="nome">Il tuo nome</Label>
        <Input
          type="text"
          id="nome"
          value={nome}
          onChange={(e) => setNome(e.target.value)}
        />
        <Label htmlFor="parola">Parola d'ordine</Label>
        <Input
          type="password"
          id="parola"
          value={parola}
          onChange={(e) => setParola(e.target.value)}
        />
      </CardContent>
      <CardFooter className="flex-col gap-2">
        <Button className="w-full" disabled={isDisabled}>
          Entra a Narnia
        </Button>
        <Button variant="outline" className="w-full" onClick={svuota}>
          Torna nella stanza
        </Button>
        {nome && <p>Ti aspettano a Narnia, {nome}</p>}
      </CardFooter>
    </Card>
  );
}
