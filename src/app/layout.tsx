import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Next.js DevOps CI/CD",
  description: "Workshop project for Git, GitHub, and GitHub Actions",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
