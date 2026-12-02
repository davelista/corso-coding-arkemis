"use client";

import { useState } from "react";
import { Button } from "@/components/ui/button";
import {
  Card,
  CardContent,
  CardDescription,
  CardFooter,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";

export default function Armadio() {
  const [nome, setNome] = useState("");
  const [parola, setParola] = useState("");

  // per chi corre
  function svuota() {
    setNome("");
    setParola("");
  }

  return (
    <Card className="w-full max-w-sm">
      <CardHeader>
        <CardTitle>L'armadio</CardTitle>
        <CardDescription>Dite il vostro nome e la parola d'ordine</CardDescription>
      </CardHeader>
      <CardContent className="flex flex-col gap-4">
        <div className="flex flex-col gap-2">
          <Label htmlFor="nome">Il tuo nome</Label>
          <Input id="nome" value={nome}
            onChange={(e) => setNome(e.target.value)} />
        </div>
        <div className="flex flex-col gap-2">
          <Label htmlFor="parola">La parola d'ordine</Label>
          <Input id="parola" type="password" value={parola}
            onChange={(e) => setParola(e.target.value)} />
        </div>
      </CardContent>
      <CardFooter className="flex flex-col gap-3">
        <Button className="w-full" disabled={!nome || !parola}>
          Entra a Narnia
        </Button>
        <Button variant="outline" className="w-full" onClick={svuota}>
          Torna nella stanza
        </Button>
        {nome && (
          <p className="text-sm text-muted-foreground">Ti aspettano a Narnia, {nome}</p>
        )}
      </CardFooter>
    </Card>
  );
}
