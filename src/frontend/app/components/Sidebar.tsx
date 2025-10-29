"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { FaBars } from "react-icons/fa";

export default function Sidebar() {
  const router = useRouter();
  const [expanded, setExpanded] = useState(false);

  const toggleSidebar = () => {
    setExpanded(!expanded);
  };

  let role = localStorage.getItem("role_id")

  if (!role) {
      router.push("/");
      return;
  }

  if(role == 1){
    return (
      <div
      className={`fixed top-0 left-0 h-screen bg-[#1E192E] overflow-hidden transition-all duration-300 ${
        expanded ? "w-[250px]" : "w-[100px]"
      }`}
    >
      <FaBars
        onClick={toggleSidebar}
        className="text-white w-7 h-7 mt-8 ml-8 cursor-pointer"
      />

      {expanded && (
        <div className="flex flex-col mt-8">
          <p
            className="text-white text-lg p-2 mx-4 mb-5 cursor-pointer rounded-lg hover:bg-[#BF3737] transition-colors"
            onClick={() => router.push("/pumps")}
          >
            Bombas
          </p>

          <p
            className="text-white text-lg p-2 mx-4 mb-5 cursor-pointer rounded-lg hover:bg-[#BF3737] transition-colors"
            onClick={() => router.push("/admin")}
          >
            Admin Dashboard
          </p>
        </div>
      )}
    </div>
    )
  }


  return (
    <div
      className={`fixed top-0 left-0 h-screen bg-[#1E192E] overflow-hidden transition-all duration-300 ${
        expanded ? "w-[250px]" : "w-[100px]"
      }`}
    >
      <FaBars
        onClick={toggleSidebar}
        className="text-white w-7 h-7 mt-8 ml-8 cursor-pointer"
      />

      {expanded && (
        <div className="flex flex-col mt-8">
          <p
            className="text-white text-lg p-2 mx-4 mb-5 cursor-pointer rounded-lg hover:bg-[#BF3737] transition-colors"
            onClick={() => router.push("/pumps")}
          >
            Bombas
          </p>
        </div>
      )}
    </div>
  );
}
