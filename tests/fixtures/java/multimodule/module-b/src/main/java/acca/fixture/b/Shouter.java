package acca.fixture.b;

import acca.fixture.a.Greeter;

public class Shouter {
    public String shout(String name) {
        return new Greeter().greet(name).toUpperCase();
    }
}
