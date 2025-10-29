"use client";
import { useRouter } from "next/navigation";

type PumpCardProps = {
  id: number;
  image: string;
  contractor: string;
  code: string;
  location: string;
};

export default function PumpCard({ id, image, contractor, code, location }: PumpCardProps) {
  const router = useRouter();

  return (
    <div className="flex flex-col items-center justify-around w-[300px] h-[500px] border rounded-lg shadow-sm hover:shadow-lg hover:scale-103">
      <div className="h-[35%] flex items-center justify-center">
        <img src={image} alt="foto da bomba" className="w-full" />
      </div>

      <div className="text-center text-black">
        <h3 className="font-semibold text-lg">{code}</h3>
        <p className="text-sm font-medium text-[#5C5C5C]">{contractor}</p>
        <p className="text-sm font-medium text-[#5C5C5C]">{location}</p>
      </div>

      <button
        className="w-[80%] py-2 px-4 bg-[#1E192E] rounded-md text-sm font-medium hover:bg-[#1E192E]/90 transition-colors"
        onClick={() => router.push(`/pumps/${id}`)}
      >
        Ver detalhes
      </button>
    </div>
  );
}
