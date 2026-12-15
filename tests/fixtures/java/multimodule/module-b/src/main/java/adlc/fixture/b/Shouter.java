package adlc.fixture.b;

import adlc.fixture.a.Greeter;

public class Shouter {
    public String shout(String name) {
        return new Greeter().greet(name).toUpperCase();
    }
}
