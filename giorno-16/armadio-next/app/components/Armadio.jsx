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

export default function Armadio() {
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
        />
        <Label htmlFor="password" className="font-bold">
          La parola d'ordine
        </Label>
        <Input
          type="password"
          id="password"
          className="border-2 rounded-sm mt-2 p-1"
        />
      </CardContent>
      <CardFooter>
        <Button className="w-full">Entra a Narnia</Button>
      </CardFooter>
    </Card>
  );
}
