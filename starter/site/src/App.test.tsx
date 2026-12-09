// The website's words, sections and fallbacks. The 3D scene needs a graphics card, so the tests check the page
// works without it (as it must for visitors whose browser cannot draw 3D).
import { render, screen } from "@testing-library/react";
import App from "./App";
import { site } from "./content";

vi.mock("./Hero3D", () => ({ default: () => <div data-testid="hero-3d" /> }));
vi.mock("lenis", () => ({ default: class { raf() {} destroy() {} } }));
beforeAll(() => {
  window.matchMedia = window.matchMedia ?? ((q: string) => ({ matches: false, media: q, addEventListener() {}, removeEventListener() {} }) as never);
  class IO { observe() {} unobserve() {} disconnect() {} }
  (window as unknown as { IntersectionObserver: unknown }).IntersectionObserver = IO;
});

test("the page says what the product is and how to get a pilot", () => {
  render(<App />);
  expect(screen.getByRole("heading", { level: 1 })).toHaveTextContent(site.tagline);
  expect(screen.getAllByRole("link", { name: site.cta.label }).length).toBeGreaterThan(0);
});

test("every step and feature from the content file appears", () => {
  render(<App />);
  [...site.steps, ...site.features].forEach((x) => expect(screen.getByText(x.title)).toBeInTheDocument());
});

test("synthetic results are labelled as synthetic", () => {
  render(<App />);
  expect(screen.getByText(/Synthetic data/)).toBeInTheDocument();
});

test("without 3D support the page still renders, with no scene", () => {
  render(<App />);
  expect(screen.queryByTestId("hero-3d")).not.toBeInTheDocument();      // jsdom has no WebGL
});
