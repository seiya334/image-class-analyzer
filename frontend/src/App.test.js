import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import App from "./App";

global.fetch = jest.fn();

describe("App Component", () => {
  beforeEach(() => {
    fetch.mockClear();
  });

  test("renders title", () => {
    fetch.mockResolvedValueOnce({
      ok: true,
      json: async () => [],
    });
    render(<App />);
    expect(screen.getByText("Image Class Analyzer")).toBeInTheDocument();
  });

  test("renders input field and submit button", () => {
    fetch.mockResolvedValueOnce({
      ok: true,
      json: async () => [],
    });
    render(<App />);
    expect(screen.getByPlaceholderText("Enter image path")).toBeInTheDocument();
    expect(screen.getByRole("button", { name: /submit/i })).toBeInTheDocument();
  });

  test("submits form with image path", async () => {
    const mockResponse = {
      success: true,
      message: "success",
      estimated_data: {
        class_: 3,
        confidence: 0.8683,
      },
    };

    fetch.mockResolvedValueOnce({
      ok: true,
      json: async () => [],
    });

    fetch.mockResolvedValueOnce({
      ok: true,
      json: async () => mockResponse,
    });

    const user = userEvent.setup();
    render(<App />);

    const input = screen.getByPlaceholderText("Enter image path");
    await user.type(input, "/image/test.jpg");
    await user.click(screen.getByRole("button", { name: /submit/i }));

    await waitFor(() => {
      expect(screen.getByText('Success: Yes')).toBeInTheDocument();
    });

    expect(screen.getByText('Message: success')).toBeInTheDocument();
  });

  test("displays error on failed request", async () => {
    fetch.mockResolvedValueOnce({
      ok: true,
      json: async () => [],
    });

    fetch.mockResolvedValueOnce({
      ok: false,
      status: 500,
    });

    const user = userEvent.setup();
    render(<App />);

    const input = screen.getByPlaceholderText("Enter image path");
    await user.type(input, "/image/test.jpg");
    await user.click(screen.getByRole("button", { name: /submit/i }));

    await waitFor(() => {
      expect(screen.getByText(/error/i)).toBeInTheDocument();
    });
  });
});
